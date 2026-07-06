"""
engine/performance/groove_template.py

Defines a reusable groove template that maps
beat positions to timing offsets measured
in MIDI ticks.
"""

from dataclasses import dataclass
from dataclasses import field


@dataclass(slots=True)
class GrooveTemplate:
    """
    Represents the rhythmic feel of a musical
    style.

    Each beat position can be assigned a timing
    offset (in MIDI ticks). These offsets are
    applied by the GrooveProcessor to create
    expressive timing variations.

    Example
    -------
    Straight:

        {
            0.0: 0,
            0.5: 0,
            1.0: 0,
            1.5: 0,
        }

    Atlanta:

        {
            0.0: 0,
            0.5: 10,
            1.0: 0,
            1.5: -6,
        }
    """

    name: str

    offsets: dict[float, int] = field(
        default_factory=dict
    )

    def offset_for(
        self,
        beat: float
    ) -> int:
        """
        Return the timing offset for the given
        beat position.

        If no offset exists, return zero.
        """

        return self.offsets.get(
            beat,
            0
        )