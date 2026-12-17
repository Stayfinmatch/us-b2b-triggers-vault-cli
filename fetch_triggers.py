#!/usr/bin/env python3
"""Zero-dependency CLI for US Daily B2B Buying-Triggers Vault."""
import argparse
import json
import os
import urllib.error
import urllib.request

DEFAULT_BASE = os.environ.get("SKDATALABS_API_BASE", "https://api.skdatalabs.com").rstrip("/")


def call_api(url: str, payload: dict, api_key: str = "") -> dict:
    headers = {"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "SKDL-Vault-CLI/1.0"}
    if api_key:
        headers["X-API-Key"] = api_key
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {e.code}: {raw[:400]}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch fresh US B2B buying-triggers from official registries.")
    ap.add_argument("--feed", default="sec_form_d", choices=["sec_form_d", "govcon", "fmcsa", "npi"])
    ap.add_argument("--query", default="", help="Optional keyword filter (e.g. AI, cloud, logistics)")
    ap.add_argument("--state", default="TX", help="2-letter US state for fmcsa/npi feeds")
    ap.add_argument("--limit", type=int, default=25, help="Batch size (free preview capped at 3)")
    ap.add_argument("--api-key", default=os.environ.get("SKDATALABS_API_KEY", ""), help="Optional Whop API key")
    args = ap.parse_args()

    action_map = {
        "sec_form_d": "b2b_sec_form_d",
        "govcon": "b2b_govcon",
        "fmcsa": "b2b_fmcsa",
        "npi": "b2b_npi",
    }
    url = f"{DEFAULT_BASE}/v1/public/terminal-demo"
    payload = {
        "action": action_map[args.feed],
        "params": {"query": args.query, "state": args.state, "limit": args.limit},
    }
    result = call_api(url, payload, api_key=args.api_key)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
