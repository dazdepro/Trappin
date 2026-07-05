"""
engine/pattern_models.py
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MelodyPattern:
    """
    Represents a reusable melody pattern loaded from a style pack.
    """

    name: str
    degrees: list[int]
    weight: float
    bars: int
    energy: float