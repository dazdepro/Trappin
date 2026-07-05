"""
engine/music/scales.py

Scale utilities for Trappin.
"""

from engine.music.notes import NOTES
from engine.models import Scale


class ScaleEngine:
    """Builds musical scales from a root note and interval pattern."""

    @staticmethod
    def build_scale(root: str, scale: Scale) -> list[str]:
        """
        Build a list of note names for a given root note and scale.

        Example:
            Root: F#
            Scale: Minor

            Returns:
            ['F#', 'G#', 'A', 'B', 'C#', 'D', 'E']
        """

        if root not in NOTES:
            raise ValueError(f"Unknown root note: {root}")

        root_index = NOTES.index(root)

        notes = []

        for interval in scale.intervals:
            note_index = (root_index + interval) % 12
            notes.append(NOTES[note_index])

        return notes