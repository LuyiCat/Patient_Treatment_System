import json
from collections import Counter

import httpx
import pytest

from extraction import data, model, notes, score
from extraction.entities import FAMILIES, validate, resolve_time


@pytest.fixture
def demo(tmp_path, monkeypatch):
    for module in (notes, model, data, score):
        monkeypatch.setattr(module, "OUT", tmp_path)
    notes.synthetic()
    return tmp_path


def test_demo_end_to_end(demo):
    gold = {r["text"]: r["entities"] for r in data.read(demo / "demo.gold.jsonl")}
    calls = []

    def handler(request):
        messages = json.loads(request.content)["messages"]
        assert request.url.host == "127.0.0.1"
        user = json.loads(messages[1]["content"])
        assert set(user) == {"text", "source", "section"}
        calls.append(user)
        payload = {"entities": gold[user["text"]]}
        content = "{}" if len(calls) == 1 else json.dumps(payload)
        return httpx.Response(
            200,
            json={
                "choices": [{"finish_reason": "stop", "message": {"content": content}}]
            },
        )

    mock = httpx.MockTransport(handler)
    run = model.infer("demo", "local", 11434, 1, mock)
    assert not (run / "predictions.jsonl").exists()
    model.infer("demo", "local", 11434, transport=mock)
    assert len(calls) == len(gold) + 1
    path = run / "predictions.jsonl"
    report = score.score("demo", path)
    assert report["strict"]["f1"] == 1 and report["span"]["gold"] == 10
    assert all(report["families"][f]["strict"]["tp"] for f in FAMILIES)
    preds = list(data.read(path))
    assert preds[0]["entities"][0]["event_time"] == "2025-01-08"
    preds[0]["entities"][1]["assertion"] = "present"
    preds[1]["entities"].append(preds[1]["entities"][0])
    preds[4]["entities"][1].pop("time_text")
    data.write(path, preds)
    report = score.score("demo", path)
    assert report["span"]["tp"] == 10 and report["strict"]["tp"] == 8
    assert report["span"]["predicted"] == 11
    data.write(path, preds[:-1])
    with pytest.raises(ValueError, match="missing"):
        score.score("demo", path)


def test_review_gate(demo):
    records = list(data.read(demo / "demo.gold.jsonl"))
    data.write(demo / "demo.A.jsonl", records)
    records[0]["reviewed"] = False
    data.write(demo / "demo.B.jsonl", records)
    with pytest.raises(ValueError, match="unreviewed"):
        score.score("demo")
    records[0]["reviewed"] = True
    records[0]["entities"].pop()
    data.write(demo / "demo.B.jsonl", records)
    assert score.score("demo")["strict"]["recall"] == 0.9
    assert len(list(data.read(demo / "demo.conflicts.jsonl"))) == 1
    assert sum(r["reviewed"] for r in data.read(demo / "demo.draft.jsonl")) == 5


def test_failed_batch(demo):
    def handler(request):
        text = json.loads(json.loads(request.content)["messages"][1]["content"])["text"]
        answer = "{}" if "fever" in text else '{"entities":[]}'
        return httpx.Response(
            200,
            json={
                "choices": [{"finish_reason": "stop", "message": {"content": answer}}]
            },
        )

    with pytest.raises(RuntimeError, match="1 failed"):
        model.infer("demo", "local", 11434, transport=httpx.MockTransport(handler))
    path = next(demo.glob("demo-*/failures.jsonl"))
    assert len(list(data.read(path))) == 1
    assert len(list((path.parent / "cache").glob("*.json"))) == 5
    assert not (path.parent / "predictions.jsonl").exists()


def test_grounding(demo):
    chunk = next(data.read(demo / "demo.jsonl"))
    entity = next(data.read(demo / "demo.gold.jsonl"))["entities"][1]
    chunk.update(start=12, text="No fever. No fever.")
    for invalid in (
        entity,
        dict(entity, name="cough", occurrence=1),
        dict(entity, occurrence=1, time_text="yesterday"),
        dict(entity, occurrence=1, relations=[]),
    ):
        with pytest.raises(ValueError):
            validate(chunk, {"entities": [invalid]})
    assert validate(chunk, {"entities": [dict(entity, occurrence=2)]})[0]["start"] == 25
    for term in ("yesterday", "___", "2024-02-31", None):
        assert resolve_time(term, chunk) == (None, None)


def test_medication_status():
    for action in ("Not Given", "Not Given per Sliding Scale", "Hold Dose"):
        assert data.admin_status(action) == "absent"
    for action in ("Stopped", "Not Stopped", "Confirmed", ""):
        assert data.admin_status(action) == "unknown"
    assert data.admin_status("Administered") == "present"


def test_lossless_sections():
    source = "Header\nFamily History:\r\n" + ("Word. " * 800) + "\nFINDINGS:\nNone"
    chunks = list(notes.sections(source))
    assert "".join(c[2] for c in chunks) == source
    for pos, _, body in chunks:
        assert source[pos : pos + len(body)] == body
        assert 0 < len(body) <= notes.LIMIT


@pytest.mark.skipif(
    not (data.DATA / "cohort_patients.csv").exists(), reason="private mini data absent"
)
def test_mini(demo):
    data.prepare()
    stats = Counter()
    for row in data.read(demo / "structured.jsonl"):
        stats[row["source"]] += 1
        if row["source"] == "diagnoses_icd":
            assert row["event_time"] is None
        if row["end_time"] and row["event_time"]:
            assert row["end_time"] >= row["event_time"]
    assert sum(stats.values()) == 73756
    assignment = notes.partitions()
    assert Counter(assignment.values()) == {"test": 12, "dev": 6, "pool": 22}
    persons = set()
    for split, n in (("test", 12), ("dev", 6)):
        sample = list(data.read(demo / f"{split}.jsonl"))
        ids = {r["subject_id"] for r in sample}
        assert len(ids) == n and not persons.intersection(ids)
        persons.update(ids)
        assert all(assignment[sid] == split for sid in ids)
        assert len({r["note_id"] for r in sample}) == 2 * n
    text = {
        r["note_id"]: r["text"]
        for t in ("discharge", "radiology")
        for r in data.rows(t)
    }
    reconstructed = {}
    for c in data.read(demo / "chunks.jsonl"):
        key = c["note_id"]
        assert c["start"] == len(reconstructed.get(key, ""))
        reconstructed[key] = reconstructed.get(key, "") + c["text"]
    assert text.keys() == reconstructed.keys()
    assert all(text[k] == reconstructed[k] for k in text)
