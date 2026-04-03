#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///

from __future__ import annotations

import argparse
import json
import os
import sys
from urllib import parse, request, error


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"Missing required environment variable: {name}")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Small probe against the Gemini API.")
    parser.add_argument(
        "--prompt",
        default="In one short sentence, what is context engineering?",
        help="Prompt to send.",
    )
    parser.add_argument(
        "--model",
        default="gemini-3-flash-preview",
        help="Gemini model id to use.",
    )
    args = parser.parse_args()

    api_key = require_env("GEMINI_API_KEY")
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{args.model}:generateContent?key={parse.quote(api_key)}"
    )
    payload = {
        "contents": [
            {
                "parts": [{"text": args.prompt}],
            }
        ]
    }
    req = request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )

    try:
        with request.urlopen(req, timeout=60) as response:
            body = json.loads(response.read().decode("utf-8"))
    except error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        print(detail, file=sys.stderr)
        raise SystemExit(f"Gemini request failed with HTTP {exc.code}") from exc

    print(body["candidates"][0]["content"]["parts"][0]["text"].strip())


if __name__ == "__main__":
    main()
