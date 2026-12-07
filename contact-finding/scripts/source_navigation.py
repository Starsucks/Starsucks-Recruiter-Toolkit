"""Create navigation leads from literal text; attribution is a separate source check."""
import re
from urllib.parse import urlsplit

URL = re.compile(r"https?://[^\s<>\"，；）)]+|(?<![@\w.-])(?:[\w-]+\.github\.io|(?:www\.)?github\.com/[\w.-]+|gitlab\.com/[\w.-]+)(?:/[\w./~-]*)?", re.I)
LABEL = re.compile(r"(?:homepage|website|portfolio|个人主页|个人网站)\s*[:：]\s*((?:[a-z0-9-]+\.)+[a-z]{2,}(?:/[\w./~-]*)?)", re.I)

def source_links(text):
    # Some profile providers join the URL and next sentence with no separator.
    text = re.sub(r"(\.github\.io)(?=I (?:am|work|study)\b)", r"\1 ", text)
    raw = [m.group() for m in URL.finditer(text)] + LABEL.findall(text)
    return list(dict.fromkeys(u if '://' in u else 'https://' + u for u in (v.rstrip('.,;。') for v in raw)))

def name_forms(display, first='', last=''):
    def clean(name):
        return re.sub(r'[^a-z0-9\u3400-\u9fff]', '', name.casefold())
    names = [display, first + ' ' + last]
    if first and last and re.fullmatch(r'[\u3400-\u9fff]+', first+last):
        names.append(last + first)
    return list(dict.fromkeys(clean(n) for n in names if len(clean(n)) >= 2))

def profile_route(url, title, identity_hit, has_contact=False, direct=False):
    host = (urlsplit(url).hostname or '').lower()
    path = urlsplit(url).path.strip('/').lower()
    if any(part in path.split('/') for part in ('commit','commits','patch','pull')): return False
    if direct: return True
    personal = (host.endswith('.github.io') or host == 'github.com' and len(path.split('/')) == 1
                or re.search(r'\b(cv|resume|homepage|portfolio|个人主页|简历)\b', title+' '+path, re.I))
    return bool(identity_hit and (personal or has_contact))
