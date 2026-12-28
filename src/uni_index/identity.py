from collections.abc import Mapping
from urllib.parse import urlsplit


def choose_identity(record: Mapping[str, object]) -> str | None:
    raw_domains = record.get("domains")
    domains = raw_domains if isinstance(raw_domains, list) else []
    cleaned: list[str] = []
    for raw in domains or []:
        text = str(raw).strip().lower()
        if text and text not in cleaned:
            cleaned.append(text)

    key = str(record.get("domain") or "").strip().lower()
    if not cleaned:
        return key or None
    if "oxford.ac.uk" in cleaned and "ox.ac.uk" in cleaned:
        return "oxford.ac.uk"

    host = ""
    raw_web_pages = record.get("web_pages")
    web_pages = raw_web_pages if isinstance(raw_web_pages, list) else []
    if web_pages:
        host = (urlsplit(str(web_pages[0])).hostname or "").lower()
    matching = [d for d in cleaned if host and (host == d or host.endswith("." + d))]
    if matching:
        return sorted(matching, key=lambda d: (-len(d), d))[0]

    if not host and key:
        return key
    return sorted(cleaned, key=lambda d: (len(d), d))[0]