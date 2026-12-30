import csv
import hashlib
import io
import secrets
from collections import defaultdict

from .db import STATE, private_file

PORTS = {"outpatient": 8101, "emergency": 8102, "inpatient": 8103}
LABELS = dict(zip(PORTS, ("门诊部", "急诊部", "住院部")))
ACCOUNTS = STATE / "模拟账号.csv"

# Permission lists are positive grants. None of the jobs can retrieve source notes.
JOBS = {
    "director": ("科主任", "科室工作量与人员安排", "none", "roster", ""),
    "senior": ("主任医师", "指定疑难病例复核", "service", "profile diagnosis history labs orders administrations", "完成专科复核"),
    "attending": ("主治医生", "分管病例诊疗复盘与带教", "service", "profile diagnosis history labs orders administrations team", "完成诊疗复核"),
    "resident": ("住院医师", "当次接诊整理与结果核查", "service", "profile diagnosis labs orders administrations", "完成当次核查"),
    "intern": ("实习医生", "指定带教病例的去标识学习", "supervised", "band teaching", "提交学习确认"),
    "head": ("护士长", "本单元排班、分床与护理进度", "station", "roster team progress", "完成护理督查"),
    "charge": ("护理组长", "本组交班、执行进度复核", "station", "team progress administrations", "完成交班复核"),
    "nurse": ("责任护士", "分床护理、医嘱与给药核对", "station", "profile labs orders administrations", "完成护理核对"),
    "treatment": ("治疗护士", "指定治疗任务的用药核对", "station", "orders administrations", "完成治疗核对"),
    "preceptor": ("带教护士", "指导护生核查指定护理任务", "station", "progress orders administrations", "完成带教复核"),
    "student": ("实习护士", "带教范围内的护理流程学习", "supervised", "band counts", "提交护理学习确认"),
    "triage": ("分诊护士", "急诊预检与分流核对", "station", "profile", "完成分诊核对"),
    "rescue": ("抢救护士", "急诊处置与给药复查", "station", "profile labs administrations", "完成抢救记录核对"),
    "desk": ("导诊护士", "核对候诊号与就诊去向", "station", "", "完成导诊核对"),
    "clerk": ("登记员", "就诊登记与队列核对", "station", "", "完成登记核对"),
    "pharmacist": ("临床药师", "指定用药医嘱和执行复核", "service", "orders administrations", "完成药学复核"),
    "auditor": ("隐私审计员", "本部门访问与拒绝事件核查", "none", "audit", ""),
}

MANAGERS = {"senior": "director", "attending": "senior", "resident": "attending",
            "intern": "attending", "pharmacist": "director", "charge": "head",
            "nurse": "charge", "preceptor": "head", "student": "preceptor",
            "treatment": "charge", "rescue": "charge", "triage": "charge", "desk": "head"}
SIZES = {"attending": 10, "resident": 10, "nurse": 6, "charge": 18, "treatment": 15,
         "rescue": 12, "triage": 25, "preceptor": 24, "pharmacist": 24}
NAMES = "陈李王赵钱林刘周苏徐朱赵何吴唐沈孙杨高江马许郭杜梁宋夏季顾方陆谢"
GIVEN = "明远 晓宁 清和 语桐 文静 敏行 思齐 之恒 舒然 若岚 知安 沐晴 嘉禾 云帆 泽宇 家宁 欣然 亦辰 晨曦 子涵".split()


def password_proof(password, salt):
    return hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt), n=2**15,
                          r=8, p=3, maxmem=67108864)


def password_hash(password):
    salt = secrets.token_hex(16)
    return salt + ":" + hashlib.sha256(password_proof(password, salt)).hexdigest()


def shifts(cur):
    # Explicit start of a new 8-hour teaching session, never reactivates a revoked assignment.
    cur.execute("""DELETE FROM hosp.session;
        UPDATE hosp.shift SET ends=now() WHERE starts<now() AND ends>now();
        INSERT INTO hosp.shift(employee,starts,ends)
        SELECT id,now(),now()+interval '8 hours' FROM hosp.staff WHERE enabled""")


def provision_roster(cur):
    for code, (title, duty, scope, fields, tasks) in JOBS.items():
        cur.execute("INSERT INTO hosp.job VALUES (%s,%s,%s,%s,%s,%s)",
                    (code, title, duty, scope, fields.split(), tasks.split()))
    cur.execute("SELECT * FROM hosp.department ORDER BY portal,code")
    departments = cur.fetchall()
    cur.execute("SELECT id,department,station FROM hosp.case_file ORDER BY ticket")
    cases = cur.fetchall()
    stream = io.StringIO()
    book = csv.writer(stream)
    book.writerow(["入口","科室或病区","岗位","模拟姓名","工号","个人初始口令","直属负责人","分管例次"])
    index = 0
    audited = set()
    for dep in departments:
        code, portal = dep["code"], dep["portal"]
        jobs = []
        if dep["kind"] != "unit" or portal == "emergency":
            jobs += ["director","senior","attending","resident","intern","pharmacist"]
        if dep["kind"] != "service":
            jobs += ["head","charge","nurse","treatment","preceptor","student","clerk"]
            jobs += {"outpatient":["desk"],"emergency":["triage","rescue"],"inpatient":[]}[portal]
        if portal not in audited:
            jobs.append("auditor")
            audited.add(portal)
        staff = defaultdict(list)
        for job in jobs:
            title, _, scope, _, _ = JOBS[job]
            key = "department" if scope == "service" or job == "intern" else "station"
            targets = [c["id"] for c in cases if c[key] == code and scope != "none"]
            size = SIZES.get(job, max(1,len(targets)))
            chunks = [targets[i:i+size] for i in range(0,len(targets),size)] or [[]]
            if scope == "supervised":
                chunks = [group[:2] for _,_,group in staff[MANAGERS[job]]]
            if job == "senior":
                chunks = [targets[::4]]
            for n, group in enumerate(chunks):
                index += 1
                managers = staff[MANAGERS.get(job)]
                manager, boss = (managers[min(n,len(managers)-1)][:2] if managers else (None,""))
                name = NAMES[(index-1)%len(NAMES)] + GIVEN[((index-1)//len(NAMES)+index)%len(GIVEN)]
                login = f"{code.lower()}.{job}{n+1:02d}"
                password = secrets.token_urlsafe(12)
                cur.execute("""INSERT INTO hosp.staff(login,name,department,job,manager,password_hash)
                    VALUES (%s,%s,%s,%s,%s,%s) RETURNING id""",
                            (login,name,code,job,manager,password_hash(password)))
                employee = cur.fetchone()["id"]
                staff[job].append((employee,login,group))
                for case_id in group:
                    cur.execute("""INSERT INTO hosp.assignment(employee,case_id,supervisor,ends)
                        VALUES (%s,%s,%s,now()+interval '90 days')""",
                                (employee,case_id,manager if scope == "supervised" else None))
                book.writerow([LABELS[portal],dep["title"],title,name,login,password,boss,len(group)])
    shifts(cur)
    private_file(ACCOUNTS, "\ufeff"+stream.getvalue())
    print(f"已建立 {index} 个独立模拟账号",flush=True)
