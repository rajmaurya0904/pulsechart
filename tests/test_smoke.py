"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import pulsechart


def test_version_is_set() -> None:
    assert pulsechart.__version__
