"""
engine/variation_engine.py

Creates musical variations of an existing melody.
"""

import random

from engine.composition_context import CompositionContext
from engine.data_loader import DataLoader
from engine.melody_models import Melody
from engine.music.scales import ScaleEngine


class VariationEngine:

    @staticmethod
    def vary(
        context: CompositionContext,
        melody: Melody
    ) -> Melody:
        """
        Create a musical variation while rebuilding
        the notes from the updated scale degrees.
        """

        degrees = melody.degrees.copy()

        if len(degrees) < 2:
            return melody

        index = random.randrange(len(degrees))

        original_degree = degrees[index]

        possible = [1, 2, 3, 4, 5, 6, 7]
        possible.remove(original_degree)

        degrees[index] = random.choice(possible)

        # Load the selected scale
        scales = DataLoader.load_scales()

        selected_scale = next(

            scale

            for scale in scales

            if scale.name == context.rules.scale

        )

        # Build notes for the current key
        scale_notes = ScaleEngine.build_scale(

            context.rules.root_note,

            selected_scale

        )

        notes = [

            scale_notes[degree - 1]

            for degree in degrees

        ]

        return Melody(

            pattern_name=melody.pattern_name + " Variation",

            notes=notes,

            degrees=degrees

        )