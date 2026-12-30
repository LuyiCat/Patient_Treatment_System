import csv
import hashlib
import io
import json
from pathlib import Path

from .db import ROOT

SOURCE = ROOT / "小数据集"
TABLES = """admissions cohort_patients d_icd_diagnoses d_icd_procedures d_labitems
diagnoses_icd discharge disease_codes emar emar_detail labevents microbiologyevents
patients pharmacy prescriptions procedures_icd radiology services summary target_admissions
transfers""".split()


def read(name):
    with (SOURCE / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint():
    h = hashlib.sha256()
    for name in ["manifest", *TABLES]:
        h.update(name.encode())
        h.update((SOURCE / (name + ".csv")).read_bytes())
    return h.hexdigest()


def normalized(value):
    return value.removesuffix(".0")


def copy_rows(cur, version):
    manifest = {Path(r["file"]).stem: r for r in read("manifest")}
    if set(manifest) != set(TABLES) - {"transfers"}:
        raise ValueError("数据清单与试点快照不一致")
    admissions = {r["hadm_id"]: r["subject_id"] for r in read("admissions")}
    emar = {(r["subject_id"], r["emar_id"]): normalized(r["hadm_id"]) for r in read("emar")}
    for name in TABLES:
        buffer = io.StringIO()
        writer = csv.writer(buffer)
        count = 0
        for count, row in enumerate(read(name), 1):
            if None in row or None in row.values():
                raise ValueError(f"{name} 第 {count} 条字段不完整")
            subject = row.get("subject_id")
            hadm = normalized(row.get("hadm_id", ""))
            if name == "emar_detail":
                hadm = emar[subject, row["emar_id"]]
            if ("hadm_id" in row or name == "emar_detail") and admissions.get(hadm) != subject:
                raise ValueError(f"{name} 第 {count} 条患者与就诊不匹配")
            content = row.pop("text", None)
            payload = json.dumps(row, ensure_ascii=False, separators=(",", ":"))
            # Line ordinal preserves repeated source records, including identical eMAR details.
            pk = {k: v for k, v in row.items() if k.endswith("_id") or k == "seq_num"}
            pk["row"] = count
            clock = next((row[k] for k in ("charttime","admittime","starttime","intime",
                                           "transfertime","chartdate") if row.get(k)), None)
            writer.writerow((version, "note" if content is not None else "structured_record",
                             name, json.dumps(pk), subject, hadm, clock, content, payload,
                             digest(content.encode()) if content is not None else None,
                             digest(f"{count}|{payload}|{content}".encode())))
            if count % 3000 == 0:
                flush(cur, buffer)
        flush(cur, buffer)
        expected = int(manifest[name]["rows"]) if name in manifest else 550
        if count != expected:
            raise ValueError(f"{name} 记录数与清单不符")
        print(name, count, flush=True)


def flush(cur, buffer):
    buffer.seek(0)
    cur.copy_expert("""COPY raw.source_doc(dataset_version_id,doc_kind,source_table,
        source_pk,source_patient_id,source_encounter_id,document_time,content_text,
        content_json,text_sha256,row_hash) FROM STDIN WITH (FORMAT csv)""", buffer)
    buffer.seek(0)
    buffer.truncate()


def import_snapshot(cur):
    checksum = fingerprint()
    cur.execute("""INSERT INTO meta.dataset_version(dataset_code,version_label,manifest_sha256)
                   VALUES ('MIMIC_HF_T2DM','IV 3.1 + Note 2.2',%s) RETURNING dataset_version_id""",
                (checksum,))
    copy_rows(cur, cur.fetchone()["dataset_version_id"])
    if fingerprint() != checksum:
        raise ValueError("导入期间源文件已改变")
    cur.execute((ROOT / "hospital" / "project.sql").read_text())
