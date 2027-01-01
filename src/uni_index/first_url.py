from uni_index.identity import choose_identity

def first_url(record: dict) -> str | None:
    pages = record.get("web_pages")
    if isinstance(pages, list) and pages and str(pages[0]).strip():
        return str(pages[0]).strip()
    key = choose_identity(record)
    if not key:
        return None
    return "https://" + key