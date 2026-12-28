import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root / "src"))

from uni_index.identity import choose_identity


def _assert_fixture_result(name: str, record: dict, expected: str | None) -> str | None:
    result = choose_identity(record)
    print(f"{name}: {result}")
    assert result == expected
    return result


def test_oxford_stays_oxford():
    record = {
        "domain": "oxford.ac.uk",
        "domains": ["oxford.ac.uk", "ox.ac.uk"],
        "web_pages": ["https://www.ox.ac.uk/"],
    }

    assert _assert_fixture_result("Oxford", record, "oxford.ac.uk") == "oxford.ac.uk"
    assert record["web_pages"][0] == "https://www.ox.ac.uk/"


def test_website_host_beats_list_order():
    record = {
        "domain": "student.eit.edu.au",
        "domains": ["student.eit.edu.au", "eit.edu.au"],
        "web_pages": ["https://www.eit.edu.au/"],
    }

    _assert_fixture_result("Website host", record, "eit.edu.au")


def test_missing_web_pages_falls_back_to_key():
    record = {
        "domain": "college.example.edu",
        "domains": ["college.example.edu", "example.edu"],
    }

    _assert_fixture_result("Missing web_pages", record, "college.example.edu")


def test_tie_is_alphabetical_not_list_order():
    record = {
        "domain": "b.example.edu",
        "domains": ["b.example.edu", "a.example.edu"],
        "web_pages": ["https://unrelated.example/"],
    }

    _assert_fixture_result("Alphabetical tie", record, "a.example.edu")


def test_empty_is_none():
    _assert_fixture_result("Empty domains", {"domains": []}, None)