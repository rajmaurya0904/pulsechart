"""Tests for pulsechart.analysis."""

from datetime import datetime

from pulsechart.analysis import detect_anomalies
from pulsechart.model import Pulse


def test_no_anomalies():
    pulses = [
        Pulse(timestamp=datetime(2024, 1, 1, 12, 0, 0), value=1.0),
        Pulse(timestamp=datetime(2024, 1, 1, 12, 1, 0), value=2.0),
        Pulse(timestamp=datetime(2024, 1, 1, 12, 2, 0), value=3.0),
    ]
    result = detect_anomalies(pulses, threshold=5.0)
    assert result == []


def test_some_anomalies():
    pulses = [
        Pulse(timestamp=datetime(2024, 1, 1, 12, 0, 0), value=1.0),
        Pulse(timestamp=datetime(2024, 1, 1, 12, 1, 0), value=6.0),  # anomaly
        Pulse(timestamp=datetime(2024, 1, 1, 12, 2, 0), value=2.0),
        Pulse(timestamp=datetime(2024, 1, 1, 12, 3, 0), value=7.0),  # anomaly
        Pulse(timestamp=datetime(2024, 1, 1, 12, 4, 0), value=3.0),
    ]
    result = detect_anomalies(pulses, threshold=5.0)
    # Should return only the pulses with |value| > 5.0, preserving order
    assert len(result) == 2
    assert result[0].value == 6.0
    assert result[1].value == 7.0


def test_negative_values():
    pulses = [
        Pulse(timestamp=datetime(2024, 1, 1, 12, 0, 0), value=-1.0),
        Pulse(timestamp=datetime(2024, 1, 1, 12, 1, 0), value=-6.0),  # anomaly
        Pulse(timestamp=datetime(2024, 1, 1, 12, 2, 0), value=2.0),
        Pulse(timestamp=datetime(2024, 1, 1, 12, 3, 0), value=-7.0),  # anomaly
    ]
    result = detect_anomalies(pulses, threshold=5.0)
    assert len(result) == 2
    assert result[0].value == -6.0
    assert result[1].value == -7.0


def test_threshold_zero():
    pulses = [
        Pulse(timestamp=datetime(2024, 1, 1, 12, 0, 0), value=0.0),
        Pulse(timestamp=datetime(2024, 1, 1, 12, 1, 0), value=0.0),
    ]
    result = detect_anomalies(pulses, threshold=0.0)
    # All values are exactly 0, so none exceed threshold
    assert result == []


def test_empty_input():
    result = detect_anomalies([], threshold=1.0)
    assert result == []