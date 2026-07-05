"""
engine/variation_engine.py

Creates musical variations of an existing melody.
"""

import random

from engine.composition_context import CompositionContext
from engine.data_loader import DataLoader
from engine.melody_models import Melody
from engine.music.scales import ScaleEngine
from engine.phrase_intent import PhraseIntent


class VariationEngine:

    @staticmethod
    def vary(
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:
        """
        Create a variation based on the musical intent.
        """

        degrees = melody.degrees.copy()

        # -------------------------
        # RESOLVE
        # -------------------------

        if intent == PhraseIntent.RESOLVE:

            # Strongly resolve the final note
            degrees[-1] = random.choice([1, 5])

        else:

            # Existing neighbour-tone behaviour

            index = random.randrange(len(degrees))

            current = degrees[index]

            neighbours = []

            if current > 1:
                neighbours.append(current - 1)

            if current < 7:
                neighbours.append(current + 1)

            if neighbours:
                degrees[index] = random.choice(neighbours)

        # -------------------------
        # Rebuild notes
        # -------------------------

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