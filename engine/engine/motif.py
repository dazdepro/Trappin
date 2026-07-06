"""
engine/motif.py

Defines the core Motif model used by the
Composition Engine.

A motif is a short melodic idea expressed
using scale degrees rather than MIDI notes,
allowing it to be reused in any key or scale.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Motif:
    """
    Represents a reusable melodic motif.

    Attributes
    ----------
    degrees:
        Scale degrees that define the melodic
        contour.

    rhythm:
        Beat positions for each degree.

    name:
        Optional identifier for debugging,
        testing, or future motif libraries.
    """

    degrees: list[int]

    rhythm: list[float]

    name: str = "Unnamed Motif"

    def length(self) -> int:
        """
        Return the number of notes in the motif.
        """

        return len(self.degrees)

    def validate(self) -> None:
        """
        Validate that the motif is internally
        consistent.
        """

        if len(self.degrees) != len(self.rhythm):

            raise ValueError(
                "Motif degrees and rhythm must "
                "have the same length."
            )