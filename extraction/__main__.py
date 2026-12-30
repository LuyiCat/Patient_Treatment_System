import argparse
import json
import os
from pathlib import Path

from .data import OUT, prepare
from .model import infer
from .score import score


def main():
    os.umask(0o077)
    OUT.mkdir(mode=0o700, exist_ok=True)
    parser = argparse.ArgumentParser(
        description="Mini cohort clinical entity extraction"
    )
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("prepare")
    for name in ("infer", "compare", "score"):
        cmd = commands.add_parser(name)
        choices = ["dev", "test"]
        if name != "compare":
            choices.append("demo")
        if name == "infer":
            choices.append("chunks")
            cmd.add_argument("--model", required=True)
            cmd.add_argument("--port", type=int, default=11434)
            cmd.add_argument("--limit", type=int)
        if name == "score":
            cmd.add_argument("predictions", type=Path)
        cmd.add_argument("split", choices=choices)
    args = parser.parse_args()
    if args.action == "prepare":
        prepare()
    elif args.action == "infer":
        if not 1 <= args.port <= 65535 or (args.limit is not None and args.limit < 1):
            parser.error("invalid port or limit")
        infer(args.split, args.model, args.port, args.limit)
    else:
        print(
            json.dumps(score(args.split, getattr(args, "predictions", None)), indent=2)
        )


if __name__ == "__main__":
    main()
