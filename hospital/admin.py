"""Local operator commands. Only the trusted owner can change assignments."""
import argparse

from .db import start, transaction


def change(cur, operation, login, ticket=None):
    cur.execute("""SELECT s.id,s.job,s.department,s.manager,s.enabled,d.portal,j.scope
        FROM hosp.staff s JOIN hosp.department d ON d.code=s.department
        JOIN hosp.job j ON j.code=s.job WHERE s.login=%s FOR UPDATE OF s""", (login,))
    user = cur.fetchone()
    if not user:
        raise ValueError("找不到工号")
    uid, site = user["id"], user["portal"]
    case_id = None
    if operation in ("disable","enable"):
        cur.execute("UPDATE hosp.staff SET enabled=%s WHERE id=%s", (operation=="enable",uid))
        cur.execute("DELETE FROM hosp.session WHERE employee=%s OR employee IN (SELECT id FROM hosp.staff WHERE manager=%s)", (uid,uid))
    elif operation in ("assign","revoke"):
        cur.execute("""SELECT id FROM hosp.case_file WHERE portal=%s AND ticket=%s""",(site,ticket))
        case = cur.fetchone()
        if not case:
            raise ValueError("该部门没有此就诊号")
        case_id = case["id"]
        if operation=="revoke":
            cur.execute("""UPDATE hosp.assignment SET revoked_at=now(),alias=gen_random_uuid()
                WHERE (employee=%s OR supervisor=%s) AND case_id=%s AND revoked_at IS NULL""",
                        (uid,uid,case_id))
            if not cur.rowcount:
                raise ValueError("没有可撤销的分管记录")
        else:
            supervisor = None
            if user["scope"]=="supervised":
                supervisor = user["manager"]
                cur.execute("""SELECT count(*) AS n FROM hosp.assignment WHERE employee=%s AND
                    case_id<>%s AND revoked_at IS NULL AND ends>now()""",(uid,case_id))
                if cur.fetchone()["n"]>=2:
                    raise ValueError("实习人员最多同时分管两例")
            cur.execute("""INSERT INTO hosp.assignment(employee,case_id,supervisor,ends)
                VALUES(%s,%s,%s,now()+interval '90 days')
                ON CONFLICT(employee,case_id) DO UPDATE SET
                revoked_at=NULL,starts=now(),ends=excluded.ends,supervisor=excluded.supervisor,
                alias=gen_random_uuid()""",(uid,case_id,supervisor))
            cur.execute("SELECT 1 FROM hosp.allowed_cases(%s) WHERE cid=%s",(uid,case_id))
            if not cur.fetchone():
                raise ValueError("科室、岗位、班次或带教资格不符，已取消分配")
    else:
        raise ValueError("未知操作")
    cur.execute("""INSERT INTO hosp.audit(employee,portal,operation,case_id,allowed)
                   VALUES(%s,%s,%s,%s,true)""",(uid,site,"owner_"+operation,case_id))


def main():
    parser = argparse.ArgumentParser(description="本机教学管理员")
    sub = parser.add_subparsers(dest="command",required=True)
    for name in ["disable","enable","assign","revoke"]:
        cmd=sub.add_parser(name)
        cmd.add_argument("login")
        if name in ("assign","revoke"):
            cmd.add_argument("ticket")
    args=parser.parse_args()
    start()
    try:
        with transaction("owner") as cur:
            change(cur,args.command,args.login,getattr(args,"ticket",None))
    except ValueError as exc:
        raise SystemExit(str(exc)) from None
    print("已更新授权并记录审计")


if __name__=="__main__":
    main()
