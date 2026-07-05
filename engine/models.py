"""
engine/models.py

Core data models for Trappin.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Scale:
    """
    Represents a musical scale.
    """

    name: str
    intervals: list[int]


@dataclass(slots=True)
class Mood:
    """
    Represents generation settings for a musical mood.
    """

    name: str
    density: float
    complexity: float
    swing: float


@dataclass(slots=True)
class ArpeggioStyle:
    """
    Represents an arpeggiator pattern.
    """

    name: str
    description: str