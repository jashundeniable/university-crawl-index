from pathlib import Path

from uni_index.first_url import first_url
from uni_index.identity import choose_identity

OXFORD = {
    "domain": "ox.ac.uk",
    "domains": ["oxford.ac.uk", "ox.ac.uk"],
    "web_pages": ["http://www.ox.ac.uk/"],
}

def test_oxford_key_and_url_differ():
    assert choose_identity(OXFORD) == "oxford.ac.uk"
    assert first_url(OXFORD) == "http://www.ox.ac.uk/"

def test_missing_website_uses_stored_key():
    record = {"domain": "college.example.edu", "domains": ["college.example.edu", "example.edu"]}
    assert first_url(record) == "https://college.example.edu"

def test_empty_is_none():
    assert first_url({}) is None

def test_module_does_not_fetch():
    source = Path("src/uni_index/first_url.py").read_text()
    assert "requests" not in source
    assert "urlopen" not in source