"""
engine/rhythm_selector.py
"""

from engine.pattern_models import RhythmPattern


class RhythmSelector:
    """
    Selects an appropriate rhythm pattern based
    on the musical energy of the melody.
    """

    @staticmethod
    def choose(
        melody_energy: str,
        rhythm_patterns: list[RhythmPattern]
    ) -> RhythmPattern:

        if not rhythm_patterns:
            raise ValueError("No rhythm patterns available.")

        preferred_name = {
            "low": "Straight Trap",
            "medium": "Push Groove",
            "high": "Late Accent"
        }.get(melody_energy.lower(), "Straight Trap")

        for pattern in rhythm_patterns:
            if pattern.name == preferred_name:
                return pattern

        # Fallback if the preferred rhythm
        # does not exist in the style pack.
        return rhythm_patterns[0]