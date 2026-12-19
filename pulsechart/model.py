"""Core data model for pulsechart."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Pulse:
    """A single measurement point in a time series."""

    timestamp: datetime
    value: float