#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///

from __future__ import annotations

import argparse
import json
import os
import sys
from urllib import request, error


URL = "https://openrouter.ai/api/v1/chat/completions"


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"Missing required environment variable: {name}")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Small probe against openrouter/free.")
    parser.add_argument(
        "--prompt",
        default="In one short sentence, what is an agent loop?",
        help="Prompt to send.",
    )
    parser.add_argument(
        "--model",
        default="openrouter/free",
        help="Model or router id. Default: openrouter/free",
    )
    args = parser.parse_args()

    payload = {
        "model": args.model,
        "messages": [{"role": "user", "content": args.prompt}],
    }
    api_key = require_env("OPENROUTER_API_KEY")
    req = request.Request(
        URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://example.local/blog-series",
            "X-Title": "blog-series-free-probe",
        },
    )

    try:
        with request.urlopen(req, timeout=60) as response:
            body = json.loads(response.read().decode("utf-8"))
    except error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        print(detail, file=sys.stderr)
        raise SystemExit(f"OpenRouter request failed with HTTP {exc.code}") from exc

    print(body["choices"][0]["message"]["content"].strip())


if __name__ == "__main__":
    main()
