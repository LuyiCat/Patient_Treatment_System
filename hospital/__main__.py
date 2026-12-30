import argparse
import multiprocessing

from .db import ROOT, pg_ctl, provision, start, transaction
from .load import fingerprint, import_snapshot
from .roster import PORTS, provision_roster, shifts
from .service import background, signal_server, supervise


def initialize():
    provision()
    with transaction("owner") as cur:
        cur.execute("SELECT pg_advisory_xact_lock(45817)")
        cur.execute("SELECT to_regclass('hosp.staff') AS existing")
        if not cur.fetchone()["existing"]:
            cur.execute((ROOT / "患者诊疗轨迹系统_数据库设计.sql").read_text())
            cur.execute((ROOT / "hospital/schema.sql").read_text())
            import_snapshot(cur)
            provision_roster(cur)
        else:
            cur.execute("SELECT manifest_sha256 FROM meta.dataset_version WHERE dataset_code='MIMIC_HF_T2DM'")
            if cur.fetchone()["manifest_sha256"] != fingerprint():
                raise SystemExit("源数据已变更，请先建立新版本。现有数据库保持不变。")
        for name in ("access.sql","api.sql"):
            cur.execute((ROOT / "hospital" / name).read_text())
        cur.execute("SELECT portal,count(*) AS n FROM hosp.case_file GROUP BY portal")
        print({r["portal"]: r["n"] for r in cur.fetchall()})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("cmd", choices=["init","serve","start","stop","shift","stop-db"])
    cmd = parser.parse_args().cmd
    if cmd == "init":
        initialize()
    elif cmd == "start":
        background()
    elif cmd == "stop":
        print("已请求停止工作台" if signal_server(b"stop") else "工作台未运行")
    elif cmd == "stop-db":
        if signal_server(b"status"):
            raise SystemExit("请先停止工作台")
        pg_ctl("-w","stop",check=True)
    elif cmd == "shift":
        start()
        with transaction("owner") as cur:
            shifts(cur)
    else:
        from .web import BIND, serve
        start()
        with transaction() as cur:
            cur.execute("SELECT 'api.request(text,text,text,uuid,text)'::regprocedure")
        processes = [multiprocessing.Process(target=serve,args=(site,host)) for site in PORTS for host in BIND]
        supervise(processes)


if __name__ == "__main__":
    main()
