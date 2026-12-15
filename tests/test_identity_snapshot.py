from pathlib import Path
import subprocess
import sys

def test_identity_count_stay_visible():
    proc = subprocess.run(
        [sys.executable, "scripts/audit_sources.py"],
        capture_output=True,
        text=True,
        check=False
    )
    out = proc.stdout
    if Path("uni_index.db").is_file():
        assert proc.returncode == 0, proc.stderr
        assert "sources, canonical and database agree" in out
    else:
        assert proc.returncode == 1
        assert "uni_index.db missing" in out
    assert "281 (2.7%)" in out
    assert "129 (1.3%)" in out
    assert "ox.ac.uk" in out
    assert "oxford.ac.uk" in out