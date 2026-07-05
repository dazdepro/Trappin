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
    # Examples:
    # ["F#4", "A4", "C#5", "A4"]

    degrees: list[int]

    rhythm_name: str

    rhythm: list[float] = field(default_factory=list)

    octave: int = 4