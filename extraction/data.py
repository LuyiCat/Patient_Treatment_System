import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "小数据集"
OUT = ROOT / ".extraction"


def rows(table):
    with (DATA / f"{table}.csv").open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def pair(row):
    return row["subject_id"], row["hadm_id"].removesuffix(".0")


def encounters():
    targets = {pair(r) for r in rows("target_admissions")}
    visits = {pair(r): r for r in rows("admissions")}
    if targets != visits.keys():
        raise ValueError("inconsistent admissions")
    return visits


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def digest(obj):
    return hashlib.sha256(encode(obj).encode()).hexdigest()


def read(path):
    with path.open(encoding="utf8") as f:
        for line in f:
            yield json.loads(line)


def write(path, records):
    temp = path.with_suffix(path.suffix + ".tmp")
    with temp.open("w", encoding="utf8") as f:
        for record in records:
            print(encode(record), file=f)
    temp.replace(path)


def admin_status(action):
    if action.startswith(
        ("Not Given", "Not Started", "Not Applied", "Not Flushed", "Hold Dose")
    ):
        return "absent"
    if action.startswith(
        (
            "Administered",
            "Delayed Administered",
            "Applied",
            "Started",
            "Restarted",
            "Flushed",
            "Delayed Started",
            "Removed Existing / Applied",
        )
    ):
        return "present"
    return "unknown"


def structured(visits, stats):
    icd = {}
    for table in ("diagnoses", "procedures"):
        icd[table] = {
            (r["icd_version"], r["icd_code"]): r["long_title"]
            for r in rows("d_icd_" + table)
        }
    labs = {r["itemid"]: r for r in rows("d_labitems")}
    details = defaultdict(list)
    for i, r in enumerate(rows("emar_detail"), 1):
        details[r["subject_id"], r["emar_id"], r["emar_seq"]].append(
            {
                "row": i,
                **{
                    k: r[k]
                    for k in (
                        "dose_given",
                        "dose_given_unit",
                        "route",
                        "product_description",
                        "complete_dose_not_given",
                        "parent_field_ordinal",
                    )
                    if r[k]
                },
            }
        )
    tables = {
        "diagnoses_icd": ("condition", None, "seq_num icd_version icd_code"),
        "procedures_icd": ("procedure", "chartdate", "seq_num icd_version icd_code"),
        "labevents": (
            "measurement",
            "charttime",
            "labevent_id itemid specimen_id value valuenum valueuom flag ref_range_lower ref_range_upper storetime",
        ),
        "microbiologyevents": (
            "measurement",
            "charttime",
            "microevent_id micro_specimen_id spec_type_desc test_itemid org_name ab_name interpretation dilution_text storetime",
        ),
        "prescriptions": (
            "medication",
            "starttime",
            "pharmacy_id poe_id drug_type dose_val_rx dose_unit_rx route doses_per_24_hrs",
        ),
        "pharmacy": (
            "medication",
            "starttime",
            "pharmacy_id poe_id proc_type status route frequency",
        ),
        "emar": (
            "medication",
            "charttime",
            "emar_id pharmacy_id poe_id event_txt storetime",
        ),
    }
    for table, (family, clock, fields) in tables.items():
        for i, r in enumerate(rows(table), 1):
            sid, hadm = pair(r)
            if (sid, hadm) not in visits:
                raise ValueError(f"unmatched encounter {table}:{i}")
            attrs = {k: r[k] for k in fields.split() if r[k]}
            issues = []
            assertion, temporal = "present", "current"
            start, end = r.get(clock) or None, r.get("stoptime") or None
            if table.endswith("_icd"):
                name = icd[table.split("_")[0]][r["icd_version"], r["icd_code"]]
                if table == "diagnoses_icd":
                    temporal = "unknown"
            elif table == "labevents":
                lab = labs[r["itemid"]]
                name = lab["label"]
                attrs["fluid"] = lab["fluid"]
            elif table == "microbiologyevents":
                name = r["test_name"]
                if not start:
                    start = r["chartdate"] or None
                    attrs["fallback"] = "chartdate"
            elif table == "emar":
                name = r["medication"]
                attrs["phase"] = "administration"
                attrs["details"] = details.pop((sid, r["emar_id"], r["emar_seq"]))
                stats["detail_rows"] += len(attrs["details"])
                assertion = admin_status(r["event_txt"])
                if assertion == "unknown":
                    issues.append("check_action")
            else:
                name = r.get("drug") or r.get("medication")
                attrs["phase"] = "order"
                # The order exists. Taking the medication is not established.
                temporal = "unknown"
            if not name:
                issues.append("missing_name")
            if clock and not start:
                issues.append("missing_start")
            if start and end and end < start:
                issues.append("reversed_interval")
                attrs["raw_stoptime"], end = end, None
            stats[table] += 1
            stats.update(issues)
            stats["needs_review"] += bool(issues)
            yield dict(
                subject_id=sid,
                hadm_id=hadm,
                source=table,
                row=i,
                event_family=family,
                name=name or None,
                subject="patient",
                assertion=assertion,
                temporality=temporal,
                event_time=start,
                end_time=end,
                time_field=attrs.get("fallback", clock),
                time_precision=("day" if len(start) == 10 else "second")
                if start
                else None,
                attributes=attrs,
                issues=issues,
            )
    if details:
        raise ValueError("orphan emar details")


def prepare():
    from .notes import prepare_notes

    visits = encounters()
    stats = Counter()
    write(OUT / "structured.jsonl", structured(visits, stats))
    report = {
        "visits": len(visits),
        "structured": stats,
        "notes": prepare_notes(visits),
    }
    (OUT / "summary.json").write_text(json.dumps(report, indent=2) + "\n")
    print(encode(report))
