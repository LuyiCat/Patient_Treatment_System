import re
from datetime import date, timedelta
from typing import Literal, get_args

from pydantic import BaseModel, ConfigDict, Field

Family = Literal["condition", "symptom", "medication", "measurement", "procedure"]
FAMILIES = get_args(Family)


class Entity(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    event_family: Family
    name: str = Field(min_length=1)
    evidence: str = Field(min_length=1)
    occurrence: int | None = Field(default=None, ge=1)
    name_occurrence: int | None = Field(default=None, ge=1)
    assertion: Literal["present", "absent", "possible", "conditional", "unknown"]
    temporality: Literal["current", "past", "hypothetical", "unknown"]
    subject: Literal["patient", "family", "other", "unknown"]
    time_text: str | None = None
    cue: str | None = None
    dose: str | None = None
    route: str | None = None
    frequency: str | None = None
    value: str | None = None


class Response(BaseModel):
    model_config = ConfigDict(extra="forbid")
    entities: list[Entity]


def locate(text, term, occurrence):
    spans = [m.start() for m in re.finditer(re.escape(term), text)]
    if not term.strip() or not spans or (occurrence is None and len(spans) != 1):
        raise ValueError("missing or ambiguous span")
    if occurrence and occurrence > len(spans):
        raise ValueError("bad occurrence")
    return spans[(occurrence or 1) - 1]


def resolve_time(phrase, chunk):
    if not phrase:
        return None, None
    try:
        if re.fullmatch(r"(?:on )?\d{4}-\d\d-\d\d", phrase, re.I):
            return date.fromisoformat(phrase[-10:]).isoformat(), "day"
        match = re.fullmatch(
            r"(\d{1,3}|one|two|three) days? (before|prior to|after) (admission|discharge)",
            phrase.lower(),
        )
        if match:
            count, direction, anchor = match.groups()
            n = int({"one": "1", "two": "2", "three": "3"}.get(count, count))
            field = "admittime" if anchor == "admission" else "dischtime"
            base = date.fromisoformat(chunk[field][:10])
            return (
                base + timedelta(days=n if direction == "after" else -n)
            ).isoformat(), "day"
    except (ValueError, OverflowError):
        pass
    return None, None


def ground(chunk, entity):
    start = locate(chunk["text"], entity.evidence, entity.occurrence) + chunk["start"]
    pos = start + locate(entity.evidence, entity.name, entity.name_occurrence)
    for field in ("time_text", "cue", "dose", "route", "frequency", "value"):
        term = getattr(entity, field)
        if term is not None and (not term.strip() or term not in entity.evidence):
            raise ValueError(f"unsupported {field}")
    when, precision = resolve_time(entity.time_text, chunk)
    return dict(
        **entity.model_dump(exclude_none=True),
        start=pos,
        end=pos + len(entity.name),
        evidence_start=start,
        evidence_end=start + len(entity.evidence),
        event_time=when,
        time_precision=precision,
    )


def validate(chunk, payload):
    result = Response.model_validate(payload)
    return [ground(chunk, e) for e in result.entities]
