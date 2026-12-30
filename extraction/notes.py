import re
from collections import Counter, defaultdict
from pathlib import Path

from .data import OUT, digest, pair, read, rows, write


def synthetic():
    chunks, gold = [], []
    for i, item in enumerate(read(Path(__file__).with_name("synthetic.jsonl"))):
        c = dict(
            source="synthetic",
            section="clinical note",
            start=0,
            text=item["text"],
            subject_id="demo",
            hadm_id="demo",
            note_id=f"demo-{i}",
            admittime="2025-01-10",
            dischtime="2025-01-15",
            charttime="2025-01-11",
        )
        c["id"] = digest(c)
        chunks.append(c)
        gold.append(dict(**item, id=c["id"], reviewed=True))
    write(OUT / "demo.jsonl", chunks)
    write(OUT / "demo.gold.jsonl", gold)


HEAD = re.compile(
    r"^(?:admission date|allergies|chief complaint|major surgical or invasive procedure|"
    r"history of present illness|past medical history|social history|family history|"
    r"physical exam|pertinent results|brief hospital course|medications on admission|"
    r"discharge (?:medications|diagnosis|condition|disposition|instructions)|followup instructions|"
    r"impression|indication|comparison|findings|technique|examination|clinical history|history|procedure):",
    re.I | re.M,
)
LIMIT = 1400


def sections(text):
    headings = [(m.start(), m.group()[:-1]) for m in HEAD.finditer(text)]
    if not headings or headings[0][0]:
        headings.insert(0, (0, "preamble"))
    for i, (pos, title) in enumerate(headings):
        stop = headings[i + 1][0] if i + 1 < len(headings) else len(text)
        while pos < stop:
            end = min(pos + LIMIT, stop)
            if end < stop:
                for sep in ("\n\n", ". ", "\n", " "):
                    cut = text.rfind(sep, pos + LIMIT // 2, end)
                    if cut >= 0:
                        end = cut + len(sep)
                        break
            yield pos, title, text[pos:end]
            pos = end


def partitions():
    groups = defaultdict(list)
    for r in rows("cohort_patients"):
        groups[r["disease_group"], r["version_group"]].append(r["subject_id"])
    result = {}
    for people in groups.values():
        for i, sid in enumerate(sorted(people, key=lambda p: digest(["mini-v1", p]))):
            result[sid] = "test" if i < 2 else "dev" if i == 2 else "pool"
    return result


def prepare_notes(visits):
    synthetic()
    splits = partitions()
    counts = Counter()
    chunks = []
    selected = defaultdict(list)
    for table in ("discharge", "radiology"):
        docs = defaultdict(list)
        for r in rows(table):
            if pair(r) not in visits or not r["text"].strip():
                raise ValueError(f"invalid {table} source")
            docs[r["subject_id"]].append(r)
        for sid, split in sorted(splits.items()):
            subset = sorted(docs[sid], key=lambda r: digest(["note-v1", r["note_id"]]))
            if not subset:
                raise ValueError(f"missing {table} coverage")
            for idx, r in enumerate(subset):
                counts[f"{split}_{table}"] += 1
                visit = visits[pair(r)]
                for start, title, body in sections(r["text"]):
                    chunk = dict(
                        source=table,
                        split=split,
                        section=title,
                        start=start,
                        text=body,
                        note_id=r["note_id"],
                        subject_id=sid,
                        hadm_id=r["hadm_id"],
                        charttime=r["charttime"],
                        admittime=visit["admittime"],
                        dischtime=visit["dischtime"],
                    )
                    chunk["id"] = digest(chunk)
                    chunks.append(chunk)
                    if idx == 0 and split != "pool":
                        selected[split].append(chunk)
    write(OUT / "chunks.jsonl", chunks)
    for split, items in selected.items():
        counts[f"{split}_sample_chunks"] = len(items)
        counts[f"{split}_sample_notes"] = len({c["note_id"] for c in items})
        write(OUT / f"{split}.jsonl", items)
        # Never overwrite annotations, including work in progress.
        for reviewer in ("A", "B", "gold"):
            path = OUT / f"{split}.{reviewer}.jsonl"
            if not path.exists():
                write(
                    path,
                    (
                        dict(
                            id=c["id"],
                            section=c["section"],
                            text=c["text"],
                            reviewed=False,
                            entities=[],
                        )
                        for c in items
                    ),
                )
    counts["chunks"] = len(chunks)
    counts["patients"] = dict(Counter(splits.values()))
    return counts
