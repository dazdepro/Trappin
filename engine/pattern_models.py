"""
engine/pattern_models.py
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MelodyPattern:
    """
    Represents a reusable melody pattern loaded
    from a style pack.
    """

    name: str

    degrees: list[int]

    weight: float

    bars: int

    energy: float


@dataclass(slots=True)
class RhythmPattern:
    """
    Represents a reusable rhythm pattern loaded
    from a style pack.
    """

    name: str

    beats: list[float]

    weight: float