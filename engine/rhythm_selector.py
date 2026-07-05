"""
engine/rhythm_selector.py
"""

import random

from engine.pattern_models import RhythmPattern


class RhythmSelector:
    """
    Selects a rhythm pattern based on the
    energy level of the melody.

    The mapping is completely data-driven.
    """

    @staticmethod
    def choose(
        melody_energy: str,
        rhythm_patterns: list[RhythmPattern]
    ) -> RhythmPattern:

        if not rhythm_patterns:
            raise ValueError(
                "No rhythm patterns available."
            )

        matching = [

            pattern

            for pattern in rhythm_patterns

            if pattern.energy.lower() == melody_energy.lower()

        ]

        if matching:

            return random.choices(

                matching,

                weights=[p.weight for p in matching],

                k=1

            )[0]

        # Fallback if the style pack
        # contains no matching rhythm.

        return random.choices(

            rhythm_patterns,

            weights=[p.weight for p in rhythm_patterns],

            k=1

        )[0]