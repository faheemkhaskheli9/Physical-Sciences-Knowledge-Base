"""Dependency-free retrieval for draft chemistry reference notes."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DOMAINS = ("fundamentals", "physical", "organic", "inorganic", "analytical",
           "biochemistry", "computational", "safety")


def records():
    for domain in DOMAINS:
        for path in sorted((ROOT / domain).glob("*.md")):
            body = path.read_text(encoding="utf-8")
            yield {"id": path.stem, "path": path.relative_to(ROOT).as_posix(),
                   "title": body.splitlines()[0].removeprefix("# "),
                   "status": "draft" if "Status: draft" in body else "unverified",
                   "content": body, "sha256": hashlib.sha256(body.encode()).hexdigest()}


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def search(query):
    terms = words(query)
    hits = []
    for record in records():
        score = len(terms & words(record["title"])) * 3
        score += len(terms & words(record["content"]))
        if score:
            hits.append((score, record))
    return sorted(hits, key=lambda hit: (-hit[0], hit[1]["id"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    find = subs.add_parser("search")
    find.add_argument("query")
    find.add_argument("-n", type=int, default=5)
    read = subs.add_parser("read")
    read.add_argument("id")
    subs.add_parser("export")
    args = parser.parse_args()
    if args.action == "search":
        if args.n < 1:
            parser.error("-n must be positive")
        hits = search(args.query)[:args.n]
        for score, record in hits:
            print(f'{score}\t{record["id"]}\t{record["title"]}\t{record["status"]}')
        return 0 if hits else 1
    if args.action == "read":
        matches = [record for record in records() if record["id"] == args.id]
        if len(matches) != 1:
            return 1
        print(matches[0]["content"], end="")
    else:
        for record in records():
            print(json.dumps(record, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
