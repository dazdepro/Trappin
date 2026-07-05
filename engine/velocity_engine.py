"""
engine/velocity_engine.py

Determines note velocities for generated melodies.
"""

import random


class VelocityEngine:
    """
    Generates expressive note velocities.

    Version 1 focuses on natural variation.
    Future versions will consider phrase intent,
    style, mood and note function.
    """

    BASE_VELOCITIES = {
        "low": 85,
        "medium": 100,
        "high": 112
    }

    HUMAN_VARIATION = 6

    @classmethod
    def generate(
        cls,
        energy: str,
        note_count: int
    ) -> list[int]:
        """
        Generate one velocity value for every note.
        """

        base = cls.BASE_VELOCITIES.get(
            energy.lower(),
            100
        )

        velocities = []

        for index in range(note_count):

            velocity = base + random.randint(
                -cls.HUMAN_VARIATION,
                cls.HUMAN_VARIATION
            )

            velocity = max(1, min(127, velocity))

            velocities.append(velocity)

        return velocities