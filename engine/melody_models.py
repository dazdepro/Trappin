"""
engine/melody_models.py
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class Melody:
    """
    Represents a generated melody.
    """

    pattern_name: str

    notes: list[str]

    degrees: list[int]

    rhythm_name: str

    rhythm: list[float] = field(default_factory=list)

    octave: int = 4

    velocities: list[int] = field(default_factory=list)