"""Run against the local teaching cluster. All test writes are rolled back."""
import csv
from contextlib import contextmanager

import pytest
from fastapi.testclient import TestClient

from hospital import web
from hospital.admin import change
from hospital.db import transaction
from hospital.roster import ACCOUNTS, JOBS, PORTS, shifts


@pytest.fixture
def db(monkeypatch):
    @contextmanager
    def unit():
        with cur.connection.cursor() as child:
            child.execute("SET LOCAL ROLE portal")
            yield child
            child.execute("RESET ROLE")

    with transaction("owner") as cur:
        try:
            shifts(cur)
            monkeypatch.setattr(web,"transaction",unit)
            yield cur
        finally:
            cur.connection.rollback()


def client(site):
    origin = f"http://127.0.0.1:{PORTS[site]}"
    return TestClient(web.create_app(site), base_url=origin,
                      headers={"Origin":origin,"X-Hospital":site})


def account(login):
    with ACCOUNTS.open(encoding="utf-8-sig") as f:
        return next(dict(login=row[4],password=row[5]) for row in csv.reader(f) if row[4]==login)


def check(ok):
    if not ok:
        pytest.fail("权限或数据断言失败", pytrace=False)


def test_snapshot(db):
    for table,n in {"raw.source_doc":122503,"core.patient":40,"core.encounter":149,
                    "core.patient_disease":40,"ref.disease_code":183,"hosp.movement":715,
                    "hosp.case_file":280,"hosp.department":32,"hosp.job":17}.items():
        db.execute("SELECT count(*) n FROM "+table)
        assert db.fetchone()["n"]==n
    db.execute("""SELECT count(*) n FROM hosp.case_file c WHERE NOT EXISTS (
      SELECT FROM hosp.staff s JOIN hosp.assignment a ON a.employee=s.id
      WHERE a.case_id=c.id AND s.job='attending' AND s.department=c.department)
      OR NOT EXISTS (SELECT FROM hosp.staff s JOIN hosp.assignment a ON a.employee=s.id
      WHERE a.case_id=c.id AND s.job='nurse' AND s.department=c.station)""")
    assert db.fetchone()["n"]==0
    db.execute("""SELECT count(*) n FROM hosp.fact f JOIN raw.source_doc d USING(doc_id)
                 WHERE f.kind='labs' AND d.content_json->>'storetime'=''""")
    assert db.fetchone()["n"]==0


def test_grants(db):
    db.execute("""SELECT bool_and(NOT has_schema_privilege('portal',nspname,'usage')) ok
        FROM pg_namespace WHERE nspname IN ('hosp','core','raw','meta','stg','ref')""")
    assert db.fetchone()["ok"]


def test_every_assignment(db):
    db.execute("""SELECT s.job,c.portal,hosp.details(s.id,a.alias,c,j.fields) payload
      FROM hosp.staff s JOIN hosp.job j ON j.code=s.job
      JOIN LATERAL hosp.allowed_cases(s.id) a ON true JOIN hosp.case_file c ON c.id=a.cid""")
    visible=set()
    for row in db:
        job,site,data=row["job"],row["portal"],row["payload"]
        visible.add(job)
        allowed={"id","ticket","done","simulated"}
        fields=JOBS[job][3].split()
        if "profile" in fields: allowed.update(["sex","age","date"])
        if "orders" in fields: allowed.add("date")
        if "history" in fields: allowed.update(["patient","history"])
        if "diagnosis" in fields and site!="emergency": allowed.update(["diagnosis","icd"])
        if "progress" in fields or "team" in fields: allowed.add("team")
        allowed.update(set(fields)&{"labs","orders","administrations","band","counts","teaching"})
        check(set(data)<=allowed)
        check(site!="emergency" or "orders" not in data)
        if job in ("student","intern"):
            check(data["ticket"].startswith("教学 ") and "date" not in data)
            check(all(set(r)=={"flag","name"} for r in data.get("teaching",[])))
        if job in ("head","clerk","desk","charge"):
            check(not set(data)&{"history","diagnosis","patient","sex","age","labs"})
        if job=="nurse" and site=="outpatient":
            check(not set(data)&{"labs","orders","administrations"})
    assert visible==set(JOBS)-{"director","auditor"}


@pytest.mark.parametrize("site,login",[
    ("inpatient","med.attending01"),("outpatient","card.attending01"),("emergency","ed.attending01"),
    ("inpatient","im.head01"),("inpatient","im.nurse01"),("inpatient","med.intern01"),
    ("emergency","ed.triage01"),("outpatient","endo.desk01"),("inpatient","im.student01")])
def test_portals(db,site,login):
    with client(site) as app:
        base="/"+site
        assert app.get(base+"/board").status_code==401
        assert app.post(base+"/login",json=account(login)).status_code==200
        board=app.get(base+"/board").json()
        check(len(board["cases"])>0)
        path=base+"/cases/"+board["cases"][0]["id"]
        detail=app.get(path)
        assert detail.status_code==200
        assert detail.headers["cache-control"]=="no-store"
        check(not any(field in detail.text for field in ("subject_id","hadm_id","note_id","content_text","password_hash")))
        assert app.get(base+"/audit").status_code==403
        assert app.post(path+"/complete",json={"task":"非岗位任务"}).status_code==403
        task={"task":board["actions"][0]}
        assert app.post(path+"/complete",json=task).status_code==200
        assert app.post(path+"/complete",json=task).status_code==409
        assert app.post(base+"/logout",json={}).status_code==200
        assert app.get(path).status_code==401


@pytest.mark.parametrize("change",["supervisor","revoked","shift","disabled","unit","timeout"])
def test_dynamic_revocation(db,change):
    with client("inpatient") as app:
        assert app.post("/inpatient/login",json=account("med.intern01")).status_code==200
        alias=app.get("/inpatient/board").json()["cases"][0]["id"]
        path="/inpatient/cases/"+alias
        assert app.get(path).status_code==200
        db.execute({"supervisor":"DELETE FROM hosp.shift WHERE starts<=now() AND ends>now() AND employee IN (SELECT manager FROM hosp.staff WHERE login='med.intern01')",
                    "revoked":"UPDATE hosp.assignment SET revoked_at=now() WHERE alias=%s",
                    "shift":"DELETE FROM hosp.shift WHERE employee IN (SELECT id FROM hosp.staff WHERE login='med.intern01')",
                    "disabled":"UPDATE hosp.staff SET enabled=false WHERE login='med.intern01'",
                    "unit":"UPDATE hosp.staff SET department='CMED' WHERE login='med.intern01'",
                    "timeout":"UPDATE hosp.session SET last_seen=now()-interval '21 min'"}[change],
                   (alias,) if change=="revoked" else ())
        response=app.get(path)
        assert response.status_code in (401,403) and response.json()=={}
        db.execute("SELECT allowed FROM hosp.audit WHERE operation='detail' ORDER BY id DESC LIMIT 1")
        assert db.fetchone()["allowed"] is False


def test_scope_and_audit(db):
    with client("inpatient") as app:
        assert app.post("/inpatient/login",json=account("ed.attending01")).status_code==401
        assert app.post("/inpatient/login",json=account("med.attending01")).status_code==200
        db.execute("""SELECT alias FROM hosp.assignment a JOIN hosp.staff s ON s.id=a.employee
                      WHERE login IN ('med.attending02','ed.attending01','cmed.attending01')""")
        aliases=db.fetchall()
        assert aliases
        for row in aliases:
            result=app.get("/inpatient/cases/"+row["alias"])
            assert result.status_code==403 and result.json()=={}
        db.execute("SELECT login FROM hosp.staff s JOIN hosp.department d ON s.department=d.code WHERE portal='inpatient' AND job='auditor'")
        assert app.post("/inpatient/login",json=account(db.fetchone()["login"])).status_code==200
        assert app.get("/inpatient/board").json()["cases"]==[]
        log=app.get("/inpatient/audit").json()
        check(any(not entry["allowed"] for entry in log))
        check(all(set(entry)=={"job","login","op","time","allowed"} for entry in log))


def test_login_policy(db):
    with client("outpatient") as app:
        user=account("card.clerk01")
        assert app.post("/outpatient/login",json=user,headers={"Origin":"http://127.0.0.1:8102"}).status_code==403
        for _ in range(5):
            assert app.post("/outpatient/login",json=dict(user,password="incorrect")).status_code==401
        assert app.post("/outpatient/login",json=user).status_code==401
        db.execute("SELECT locked_until>now() AS locked FROM hosp.staff WHERE login='card.clerk01'")
        assert db.fetchone()["locked"]


def test_emergency_window(db):
    db.execute("""SELECT c.starts,c.ends,hosp.details(s.id,a.alias,c,j.fields) payload
        FROM hosp.staff s JOIN hosp.job j ON s.job=j.code JOIN hosp.assignment a ON s.id=a.employee
        JOIN hosp.case_file c ON a.case_id=c.id WHERE c.portal='emergency' AND s.job='attending'""")
    total=0
    for row in db:
        for kind in ("labs","administrations"):
            for item in row["payload"].get(kind,[]):
                total+=1
                check(row["starts"].strftime("%Y-%m-%d %H:%M") <= item["time"] <= row["ends"].strftime("%Y-%m-%d %H:%M"))
    assert total>0


def test_operator_changes(db):
    db.execute("""SELECT c.ticket,c.id FROM hosp.case_file c JOIN hosp.assignment a ON c.id=a.case_id
        JOIN hosp.staff s ON s.id=a.employee WHERE s.login='med.intern01' LIMIT 1""")
    case=db.fetchone()
    def visible():
        db.execute("""SELECT 1 FROM hosp.staff s CROSS JOIN LATERAL hosp.allowed_cases(s.id) ac
                       WHERE s.login='med.intern01' AND ac.cid=%s""",(case["id"],))
        return bool(db.fetchone())
    assert visible()
    change(db,"disable","med.attending01")
    assert not visible()
    change(db,"enable","med.attending01")
    change(db,"revoke","med.attending01",case["ticket"])
    assert not visible()
    change(db,"assign","med.attending01",case["ticket"])
    assert not visible()
    change(db,"assign","med.intern01",case["ticket"])
    assert visible()
    with pytest.raises(ValueError):
        change(db,"assign","cmed.attending01",case["ticket"])
