"""
engine/variation_engine.py

Creates musical variations of an existing melody.
"""

import random

from engine.melody_models import Melody


class VariationEngine:

    @staticmethod
    def vary(melody: Melody) -> Melody:
        """
        Create a simple variation by changing one scale degree.
        """

        degrees = melody.degrees.copy()
        notes = melody.notes.copy()

        if len(degrees) < 2:
            return melody

        index = random.randrange(len(degrees))

        original_degree = degrees[index]

        possible = [1, 2, 3, 4, 5, 6, 7]
        possible.remove(original_degree)

        degrees[index] = random.choice(possible)

        # For now we'll mark the note as varied.
        # In the next sprint we'll rebuild the actual note properly.
        notes[index] = notes[index] + "*"

        return Melody(

            pattern_name=melody.pattern_name + " Variation",

            notes=notes,

            degrees=degrees

        )