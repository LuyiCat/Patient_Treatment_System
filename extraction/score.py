from collections import Counter

from .data import OUT, read, write
from .entities import Entity, FAMILIES, validate


def indexed(path):
    result = {}
    for row in read(path):
        if row["id"] in result:
            raise ValueError(f"duplicate chunk in {path.name}")
        result[row["id"]] = row
    return result


def checked(chunk, record, human):
    if human:
        if record.get("reviewed") is not True or record.get("text") != chunk["text"]:
            raise ValueError("unreviewed or changed text")
        items = validate(chunk, {"entities": record["entities"]})
        if len({(e["start"], e["end"], e["event_family"]) for e in items}) != len(
            items
        ):
            raise ValueError("duplicate gold entity")
        return items
    fields = Entity.model_fields
    items = validate(
        chunk,
        {
            "entities": [
                {k: v for k, v in e.items() if k in fields} for e in record["entities"]
            ]
        },
    )
    if items != record["entities"]:
        raise ValueError("prediction inconsistent with source")
    return items


SPAN = ("id", "event_family", "start", "end")
STRICT = SPAN + ("assertion", "subject", "temporality", "time_text", "event_time")


def metric(truth, pred, keys):
    def bag(items):
        return Counter(tuple(e.get(k) for k in keys) for e in items)

    tp = sum((bag(truth) & bag(pred)).values())
    g, p = len(truth), len(pred)
    return dict(
        tp=tp,
        gold=g,
        predicted=p,
        precision=tp / p if p else None,
        recall=tp / g if g else None,
        f1=2 * tp / (g + p) if g + p else None,
    )


def score(split, predictions=None):
    chunks = indexed(OUT / f"{split}.jsonl")
    first = indexed(
        OUT / f"{split}.gold.jsonl" if predictions else OUT / f"{split}.A.jsonl"
    )
    second = indexed(predictions or OUT / f"{split}.B.jsonl")
    if not chunks or chunks.keys() != first.keys() or chunks.keys() != second.keys():
        raise ValueError("missing, extra or stale chunks")
    gold, pred, conflicts, draft = [], [], [], []
    for key, chunk in chunks.items():
        try:
            a = checked(chunk, first[key], True)
            b = checked(chunk, second[key], predictions is None)
        except (ValueError, KeyError, TypeError):
            raise ValueError(f"unreviewed or invalid data in chunk {key}") from None
        if not predictions:
            agreed = sorted(a, key=str) == sorted(b, key=str)
            if not agreed:
                conflicts.append(dict(id=key, A=a, B=b))
            draft.append(
                dict(
                    first[key],
                    reviewed=agreed,
                    entities=first[key]["entities"] if agreed else [],
                )
            )
        gold.extend(dict(id=key, **e) for e in a)
        pred.extend(dict(id=key, **e) for e in b)
    if not predictions:
        write(OUT / f"{split}.conflicts.jsonl", conflicts)
        write(OUT / f"{split}.draft.jsonl", draft)
    if not gold:
        raise ValueError("empty reference set")
    result = {"span": metric(gold, pred, SPAN), "strict": metric(gold, pred, STRICT)}
    result["by_assertion"] = {
        label: metric(
            [e for e in gold if e["assertion"] == label],
            [e for e in pred if e["assertion"] == label],
            SPAN,
        )
        for label in ("present", "absent", "possible", "conditional", "unknown")
    }
    for field in ("assertion", "subject", "temporality", "time_text", "dose", "value"):
        result[field] = metric(
            [e for e in gold if e.get(field)],
            [e for e in pred if e.get(field)],
            SPAN + (field,),
        )
    result["families"] = {}
    for family in FAMILIES:
        a = [e for e in gold if e["event_family"] == family]
        b = [e for e in pred if e["event_family"] == family]
        result["families"][family] = dict(
            span=metric(a, b, SPAN), strict=metric(a, b, STRICT)
        )
    return result
