from urllib.parse import urlsplit

def choose_identity(domains: list, web_pages: list | None = None) -> str | None:
    cleaned: list[str] = []
    for raw in domains or []:
        text = str(raw).strip().lower()
        if text and text not in cleaned:
            cleaned.append(text)
    if not cleaned:
        return None
    if "oxford.ac.uk" in cleaned and "ox.ac.uk" in cleaned:
        return "oxford.ac.uk"
    host = ""
    if web_pages:
        host = (urlsplit(str(web_pages[0])).hostname or "").lower()
    matching = [d for d in cleaned if host and (host == d or host.endswith("." + d))]
    if matching:
        return sorted(matching, key=lambda d: (-len(d), d))[0]
    return sorted(cleaned, key=lambda d: (len(d), d))[0]