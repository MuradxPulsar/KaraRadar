import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_cli_parser_builds():
    """CLI arqumentləri təkrarlanmırsa --help xətasız işləməlidir."""
    res = subprocess.run(
        [sys.executable, str(ROOT / "main.py"), "--help"],
        capture_output=True, text=True, timeout=60,
    )
    assert res.returncode == 0, res.stderr
