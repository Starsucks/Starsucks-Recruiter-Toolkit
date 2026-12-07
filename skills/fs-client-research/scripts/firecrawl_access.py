#!/usr/bin/env python3
"""Firecrawl 公开搜索/正文读取：仅免密钥，不读取任何账户凭据。"""
import argparse
import hashlib
import ipaddress
import json
from pathlib import Path
import sys
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler

API = "https://api.firecrawl.dev/v2/"
LINKS = {
    "注册或登录自己的账户": "https://www.firecrawl.dev/signin",
    "价格与升级自己的账户": "https://www.firecrawl.dev/pricing",
    "管理自己的API密钥": "https://www.firecrawl.dev/app/api-keys",
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def now():
    return datetime.now(timezone.utc).isoformat()


def public_url(value):
    parts = urlsplit(value)
    host = (parts.hostname or "").lower()
    if parts.scheme not in ("http", "https") or not host or parts.username or parts.password:
        raise ValueError("需要无登录信息的公开 HTTP/HTTPS URL")
    if host == "localhost" or host.endswith((".localhost", ".local", ".internal")):
        raise ValueError("仅接受公开网页")
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        address = None
    if address is not None and not address.is_global:
        raise ValueError("不接受私有/本机 IP")
    return value


def payload_for(operation, value, limit=3, fresh=False):
    if operation == "scrape":
        body = {"url": public_url(value), "formats": ["markdown"], "onlyMainContent": True}
        if fresh:
            body["maxAge"] = 0
        return body
    if not value.strip() or not 1 <= limit <= 10:
        raise ValueError("检索词不能为空，limit 为 1 至 10")
    return {"query": value, "limit": limit, "sources": [{"type": "web"}], "domainTools": False}


def stopped(reason, status=None, code=None):
    return {"ok": False, "mode": "keyless", "network_requests": 1,
            "checked_at": now(), "reason": reason, "http_status": status,
            "code": code, "next_step": "停止本项采集，保留已有结果。用户自行注册/升级并配置自己的 Key 后，另行明确授权账户调用；本脚本不支持付费或自动切换。",
            "links": LINKS}


def acquire(operation, body, cache_dir, ttl=21600, fresh=False, timeout=60, opener=None):
    # 请求身份完全由公开参数决定；不读取环境 Key、CLI 配置、netrc 或 OAuth。
    fingerprint = hashlib.sha256(json.dumps([operation, body], sort_keys=True).encode()).hexdigest()
    cache = Path(cache_dir) / (fingerprint + ".json") if cache_dir else None
    if cache and not fresh:
        try:
            saved = json.loads(cache.read_text(encoding="utf-8"))
            age = time.time() - saved["saved_epoch"]
            if ttl > 0 and saved["request_sha256"] == fingerprint and 0 <= age <= ttl and saved["result"]["ok"]:
                result = dict(saved["result"], cache_hit=True, network_requests=0)
                result["cache_age_seconds"] = round(age, 2)
                return result
        except (OSError, ValueError, KeyError, TypeError):
            pass
    request = Request(API + operation, data=json.dumps(body).encode("utf-8"), method="POST",
                      headers={"Content-Type": "application/json", "Accept": "application/json"})
    try:
        with (opener or build_opener(NoRedirect())).open(request, timeout=timeout) as response:
            http_status = response.status
            raw = response.read(4_000_001)
            if len(raw) > 4_000_000:
                return stopped("响应超过 4MB，请缩小请求", http_status)
            data = json.loads(raw)
    except HTTPError as exc:
        # 不原样回显可能含会话链接的错误体，也不重试或换账户。
        try:
            error = json.loads(exc.read(100_000))
            code = error.get("code") if isinstance(error, dict) else None
        except (ValueError, OSError):
            code = None
        reason = {401: "免密钥请求未获接受", 402: "额度不足或本功能要求账户",
                  403: "服务拒绝当前访问/要求额外授权", 429: "免费接口限流或额度已用尽"}.get(exc.code, "服务 HTTP 错误")
        return stopped(reason, exc.code, code)
    except (URLError, OSError, TimeoutError):
        return stopped("当前环境网络不可达或请求超时")
    except (ValueError, UnicodeError):
        return stopped("响应不是有效 JSON")
    if not isinstance(data, dict) or data.get("success") is not True:
        return stopped("接口未确认成功", http_status, data.get("code") if isinstance(data, dict) else None)
    content = data.get("data")
    if operation == "scrape":
        if not isinstance(content, dict):
            return stopped("缺少正文响应", http_status)
        metadata = content.get("metadata") or {}
        if not isinstance(metadata, dict):
            return stopped("源网页元数据结构不符", http_status)
        source_status = metadata.get("statusCode")
        if source_status is not None and (not str(source_status).isdigit() or not 200 <= int(source_status) < 300):
            return stopped("源网页读取失败，不能当已读全文", http_status, str(source_status))
        if not isinstance(content.get("markdown"), str) or not content["markdown"].strip():
            return stopped("源网页没有可读正文", http_status)
    elif not isinstance(content, dict) or not isinstance(content.get("web"), list):
        return stopped("搜索响应结构不符", http_status)
    result = {"ok": True, "mode": "keyless", "operation": operation,
              "request_sha256": fingerprint, "retrieved_at": now(), "http_status": http_status,
              "cache_hit": False, "network_requests": 1, "data": content}
    if cache:
        try:
            cache.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            cache.write_text(json.dumps({"saved_epoch": time.time(), "request_sha256": fingerprint,
                                        "result": result}, ensure_ascii=False), encoding="utf-8")
            cache.chmod(0o600)
        except OSError:
            result["cache_warning"] = "结果已返回，但本地缓存未保存"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["search", "scrape", "status"])
    parser.add_argument("value", nargs="?")
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--cache-dir", default=".erc-cache/firecrawl")
    parser.add_argument("--ttl", type=int, default=21600, help="缓存有效秒数；0 禁止缓存复用")
    parser.add_argument("--fresh", action="store_true", help="重新采集；不复用本地缓存")
    parser.add_argument("--timeout", type=int, default=60)
    args = parser.parse_args()
    if args.operation == "status":
        result = {"mode": "keyless_only", "credentials_read": False, "initialization_required": False,
                  "capabilities": ["search", "scrape"], "network_tested": False,
                  "note": "仅离线能力检查，不证明当前网络/额度可用", "links": LINKS}
    else:
        if not args.value or args.ttl < 0 or not 1 <= args.timeout <= 120:
            parser.error("需要检索词/URL、非负 ttl 和 1—120 秒 timeout")
        try:
            body = payload_for(args.operation, args.value, args.limit, args.fresh)
        except ValueError as exc:
            parser.error(str(exc))
        result = acquire(args.operation, body, args.cache_dir, args.ttl, args.fresh, args.timeout)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if result.get("ok") is False else 0


if __name__ == "__main__":
    sys.exit(main())
