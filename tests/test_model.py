"""Tests for pulsechart.model."""

from datetime import datetime

from pulsechart.model import Pulse


def test_pulse_fields() -> None:
    ts = datetime(2024, 1, 1, 12, 0, 0)
    pulse = Pulse(timestamp=ts, value=3.14)
    assert pulse.timestamp is ts
    assert pulse.value == 3.14


def test_pulse_repr_includes_field_names() -> None:
    pulse = Pulse(timestamp=datetime(2024, 1, 1), value=1.0)
    r = repr(pulse)
    assert "timestamp" in r
    assert "value" in r