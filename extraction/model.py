import json
from pathlib import Path

import httpx

from .data import OUT, digest, encode, read, write
from .entities import validate

PROMPT = Path(__file__).with_name("prompt.txt").read_text(encoding="utf8")


def predict(client, url, model, chunk):
    messages = [
        {"role": "system", "content": PROMPT},
        {
            "role": "user",
            "content": encode({k: chunk[k] for k in ("source", "section", "text")}),
        },
    ]
    for attempt in range(2):
        try:
            res = client.post(
                url,
                json=dict(
                    model=model,
                    messages=messages,
                    temperature=0,
                    max_tokens=8192,
                    response_format={"type": "json_object"},
                ),
            )
            res.raise_for_status()
            choice = res.json()["choices"][0]
            if choice.get("finish_reason") != "stop":
                raise ValueError("generation did not finish")
            payload = json.loads(choice["message"]["content"])
            return validate(chunk, payload)
        except (
            KeyError,
            IndexError,
            ValueError,
            TypeError,
            httpx.TransportError,
        ) as exc:
            if attempt:
                raise RuntimeError(
                    f"invalid response for {chunk['id']} ({type(exc).__name__})"
                ) from None
            messages.append(
                {
                    "role": "user",
                    "content": "Retry. Return complete JSON. Check exact quotes, whitespace, occurrence indexes and all required labels.",
                }
            )


def infer(split, model, port, limit=None, transport=None):
    url = f"http://127.0.0.1:{port}/v1/chat/completions"
    chunks = list(read(OUT / f"{split}.jsonl"))
    config = dict(
        model=model,
        prompt=PROMPT,
        temperature=0,
        max_tokens=8192,
        url=url,
        version=1,
        sample=digest([c["id"] for c in chunks]),
    )
    run = OUT / f"{split}-{digest(config)[:16]}"
    run.mkdir(exist_ok=True)
    (run / "config.json").write_text(encode(config))
    cache = run / "cache"
    cache.mkdir(exist_ok=True)
    with httpx.Client(
        timeout=300, trust_env=False, follow_redirects=False, transport=transport
    ) as client:
        failures = []
        for chunk in chunks[:limit]:
            path = cache / (chunk["id"] + ".json")
            if path.exists():
                continue
            try:
                items = predict(client, url, model, chunk)
            except RuntimeError as exc:
                if isinstance(exc.__context__, httpx.TransportError):
                    raise
                failures.append({"id": chunk["id"], "error": str(exc)})
                continue
            metadata = {
                k: chunk[k]
                for k in (
                    "id",
                    "subject_id",
                    "hadm_id",
                    "note_id",
                    "source",
                    "charttime",
                    "section",
                )
            }
            write(path, [dict(**metadata, entities=items)])
    if failures:
        write(run / "failures.jsonl", failures)
        raise RuntimeError(
            f"{len(failures)} failed chunks, see {run / 'failures.jsonl'}"
        )
    if limit is None or limit >= len(chunks):
        write(run / "failures.jsonl", [])
        write(
            run / "predictions.jsonl",
            (next(read(cache / (c["id"] + ".json"))) for c in chunks),
        )
    print(run)
    return run
