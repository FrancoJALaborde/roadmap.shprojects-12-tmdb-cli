import sys
import os
import pytest
from tmdb_app import cli

def test_main_no_api_key(monkeypatch):
    """Test CLI exits if no API key is provided."""
    test_args = ["cli.py", "--type", "popular"]
    monkeypatch.setattr(sys, "argv", test_args)
    with pytest.raises(SystemExit) as e:
        cli.main()
    assert e.value.code == 1

@pytest.mark.skipif(
    not os.environ.get("TMDB_API_KEY"),
    reason="TMDB_API_KEY environment variable not set."
)
def test_main_success(monkeypatch):
    """Test CLI runs successfully with valid arguments."""
    test_args = [
        "cli.py",
        "--type", "popular",
        "--api-key", os.environ["TMDB_API_KEY"],
        "--limit", "1"
    ]
    monkeypatch.setattr(sys, "argv", test_args)
    # Should not raise SystemExit with error
    try:
        cli.main()
    except SystemExit as e:
        assert e.code == 0
