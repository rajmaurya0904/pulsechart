"""Anomaly detection for pulse time-series data."""

from pulsechart.model import Pulse


def detect_anomalies(pulses: list[Pulse], threshold: float) -> list[Pulse]:
    """Return pulses whose absolute value exceeds the given threshold.

    Parameters:
        pulses: ordered time-series measurements.
        threshold: magnitude cutoff; pulses with |value| > threshold are anomalies.

    Returns:
        A new list containing only the anomalous Pulse objects, preserving
        their original order.
    """
    return [p for p in pulses if abs(p.value) > threshold]
