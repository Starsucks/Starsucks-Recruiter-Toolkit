#!/usr/bin/env python3
"""Small keyless Search/Scrape client. Never reads or sends account credentials."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


API_BASE = "https://api.firecrawl.dev/v2"


def build_request(operation, value, limit=5):
    if operation == "search":
        if not value.strip() or not 1 <= limit <= 10:
            raise ValueError("Search requires a nonempty query and limit between 1 and 10")
        payload = {"query": value, "limit": limit, "sources": [{"type": "web"}]}
    elif operation == "scrape":
        url = urlsplit(value)
        if url.scheme not in ("http", "https") or not url.hostname or url.username or url.password:
            raise ValueError("Scrape requires a public HTTP(S) URL without embedded credentials")
        payload = {"url": value, "formats": ["markdown"], "onlyMainContent": True}
    else:
        raise ValueError("Only search and scrape are supported")
    return Request(
        API_BASE + "/" + operation,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )


def fetch(request):
    """One request, no retries or authenticated fallback. Preserve service errors."""
    retry_after = None
    try:
        with urlopen(request, timeout=45) as response:
            status = response.status
            body = response.read().decode("utf-8", errors="replace")
    except HTTPError as error:
        status = error.code
        retry_after = error.headers.get("Retry-After") if error.headers else None
        body = error.read().decode("utf-8", errors="replace")
    except (URLError, TimeoutError, OSError) as error:
        return {"http_status": None, "success": False,
                "error": "Network request failed: " + str(error)}, 2
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        data = {"success": False, "error": "Service returned non-JSON content",
                "response_excerpt": body[:2000]}
    success = 200 <= status < 300 and isinstance(data, dict) and data.get("success") is True
    result = {"http_status": status, "success": success, "response": data}
    if retry_after is not None:
        result["retry_after"] = retry_after
    return result, 0 if success else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("search", "scrape"))
    parser.add_argument("value", help="Public search query or HTTP(S) URL")
    parser.add_argument("--limit", type=int, default=5, help="Search result limit, 1–10")
    parser.add_argument("--output", type=Path, help="Create a new JSON file; never overwrite")
    parser.add_argument("--dry-run", action="store_true", help="Show request without network access")
    args = parser.parse_args(argv)
    try:
        request = build_request(args.operation, args.value, args.limit)
    except ValueError as error:
        parser.error(str(error))
    # Reserve the output before making any network request to avoid wasted quota.
    destination = None
    if args.output:
        try:
            destination = args.output.open("x", encoding="utf-8")
        except OSError as error:
            parser.error("Cannot create output: " + str(error))
    try:
        envelope = {"mode": "keyless", "authorization_sent": False,
                    "collected_at": datetime.now(timezone.utc).isoformat(),
                    "operation": args.operation}
        if args.dry_run:
            envelope.update({"dry_run": True, "endpoint": request.full_url,
                             "headers": dict(request.header_items()),
                             "payload": json.loads(request.data)})
            code = 0
        else:
            result, code = fetch(request)
            envelope.update(result)
        serialized = json.dumps(envelope, ensure_ascii=False, indent=2) + "\n"
        if destination:
            destination.write(serialized)
            print(json.dumps({"output": str(args.output), "mode": "keyless",
                              "dry_run": args.dry_run, "exit_code": code}, ensure_ascii=False))
        else:
            sys.stdout.write(serialized)
        return code
    finally:
        if destination:
            destination.close()


if __name__ == "__main__":
    sys.exit(main())
