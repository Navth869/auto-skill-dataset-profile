#!/usr/bin/env python3
"""Check that a skill entry file (SKILL.md) stays within token and word budgets."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

TOKEN_RE = re.compile(r"[A-Za-z0-9_]+|[^\sA-Za-z0-9_]")


def count_tokens(text: str) -> int:
    if not text:
        return 0
    return max(math.ceil(len(text) / 4), math.ceil(len(TOKEN_RE.findall(text)) * 1.1))


def split_frontmatter(md_text: str) -> tuple[str, str]:
    normalized = md_text.replace("\r\n", "\n")
    if normalized.startswith("---\n"):
        end = normalized.find("\n---\n", 4)
        if end != -1:
            return normalized[4:end], normalized[end + 5 :]
    return "", normalized


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate SKILL.md token and word budgets.")
    parser.add_argument("path", help="Path to SKILL.md")
    parser.add_argument("--max-tokens", type=int, default=500, help="Max total tokens (default: 500)")
    parser.add_argument("--max-body-words", type=int, default=150, help="Max body words (default: 150)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    if args.max_tokens < 1 or args.max_body_words < 1:
        print("Error: limits must be positive integers.", file=sys.stderr)
        return 2

    target = Path(args.path)
    if not target.is_file():
        print(f"Error: file not found: {target}", file=sys.stderr)
        return 2

    text = target.read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    total_tokens = count_tokens(text)
    fm_tokens = count_tokens(fm)
    body_words = len(body.split())

    errors: list[str] = []
    if not fm:
        errors.append("Missing YAML frontmatter delimited by --- lines.")
    else:
        if not re.search(r"^name:\s*\S+", fm, re.MULTILINE):
            errors.append("Frontmatter missing 'name'.")
        if not re.search(r"^description:\s*\S+", fm, re.MULTILINE):
            errors.append("Frontmatter missing 'description'.")
    if total_tokens > args.max_tokens:
        errors.append(f"Total tokens {total_tokens} exceeds limit {args.max_tokens}.")
    if body_words > args.max_body_words:
        errors.append(f"Body words {body_words} exceeds limit {args.max_body_words}.")

    result = {
        "file": str(target),
        "total_tokens": total_tokens,
        "frontmatter_tokens": fm_tokens,
        "body_words": body_words,
        "max_tokens": args.max_tokens,
        "max_body_words": args.max_body_words,
        "ok": len(errors) == 0,
        "errors": errors,
    }
    if args.json:
        print(json.dumps(result))
    elif errors:
        print(f"FAIL {target}: tokens={total_tokens}/{args.max_tokens} body_words={body_words}/{args.max_body_words}")
        for err in errors:
            print(f"  - {err}")
    else:
        print(
            f"OK {target}: tokens={total_tokens}/{args.max_tokens} "
            f"(frontmatter={fm_tokens}) body_words={body_words}/{args.max_body_words}"
        )
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
