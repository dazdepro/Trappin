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
        Create a variation using neighbouring scale degrees
        whenever possible.
        """

        degrees = melody.degrees.copy()

        if len(degrees) < 2:
            return melody

        index = random.randrange(len(degrees))

        current = degrees[index]

        neighbours = []

        if current > 1:
            neighbours.append(current - 1)

        if current < 7:
            neighbours.append(current + 1)

        # Edge case (should never happen)
        if not neighbours:
            neighbours = [current]

        degrees[index] = random.choice(neighbours)

        # Build notes from updated degrees

        scales = DataLoader.load_scales()

        selected_scale = next(

            scale

            for scale in scales

            if scale.name == context.rules.scale

        )

        scale_notes = ScaleEngine.build_scale(

            context.rules.root_note,

            selected_scale

        )

        notes = [

            scale_notes[d - 1]

            for d in degrees

        ]

        return Melody(

            pattern_name=melody.pattern_name + " Variation",

            notes=notes,

            degrees=degrees

        )