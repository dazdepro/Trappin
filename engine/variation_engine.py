"""
engine/variation_engine.py

Musical variation techniques.
"""

import random

from engine.composition_context import CompositionContext
from engine.data_loader import DataLoader
from engine.melody_models import Melody
from engine.music.scales import ScaleEngine


class VariationEngine:

    @staticmethod
    def _scale_notes(context: CompositionContext):

        scales = DataLoader.load_scales()

        selected_scale = next(
            scale
            for scale in scales
            if scale.name == context.rules.scale
        )

        return ScaleEngine.build_scale(
            context.rules.root_note,
            selected_scale
        )

    @staticmethod
    def _build_melody(
        context: CompositionContext,
        pattern_name: str,
        degrees: list[int]
    ) -> Melody:

        scale_notes = VariationEngine._scale_notes(context)

        notes = [
            scale_notes[d - 1]
            for d in degrees
        ]

        return Melody(
            pattern_name=pattern_name,
            notes=notes,
            degrees=degrees
        )

    @staticmethod
    def _choose_note_index(length: int) -> int:
        """
        Preserve motif identity by favouring
        middle notes over the first and last.
        """

        if length == 1:
            return 0

        if length == 2:
            return random.choices(
                [0, 1],
                weights=[20, 80],
                k=1
            )[0]

        indices = list(range(length))
        weights = []

        for i in indices:

            if i == 0:
                weights.append(5)

            elif i == length - 1:
                weights.append(15)

            else:
                weights.append(80)

        return random.choices(
            indices,
            weights=weights,
            k=1
        )[0]

    @staticmethod
    def neighbor(
        context: CompositionContext,
        melody: Melody
    ) -> Melody:

        degrees = melody.degrees.copy()

        index = VariationEngine._choose_note_index(
            len(degrees)
        )

        current = degrees[index]

        neighbours = []

        if current > 1:
            neighbours.append(current - 1)

        if current < 7:
            neighbours.append(current + 1)

        if neighbours:
            degrees[index] = random.choice(neighbours)

        return VariationEngine._build_melody(
            context,
            melody.pattern_name + " Variation",
            degrees
        )

    @staticmethod
    def repeat(
        context: CompositionContext,
        melody: Melody
    ) -> Melody:

        degrees = melody.degrees.copy()

        if len(degrees) > 1:

            index = VariationEngine._choose_note_index(
                len(degrees)
            )

            if index > 0:
                degrees[index] = degrees[index - 1]

        return VariationEngine._build_melody(
            context,
            melody.pattern_name + " Repeat",
            degrees
        )

    @staticmethod
    def passing(
        context: CompositionContext,
        melody: Melody
    ) -> Melody:

        degrees = melody.degrees.copy()

        index = VariationEngine._choose_note_index(
            len(degrees)
        )

        current = degrees[index]

        if current < 7:
            degrees[index] += 1

        elif current > 1:
            degrees[index] -= 1

        return VariationEngine._build_melody(
            context,
            melody.pattern_name + " Passing",
            degrees
        )

    @staticmethod
    def resolve(
        context: CompositionContext,
        melody: Melody
    ) -> Melody:

        degrees = melody.degrees.copy()

        if degrees[-1] not in (1, 5):
            degrees[-1] = random.choices(
                [1, 5],
                weights=[70, 30],
                k=1
            )[0]

        return VariationEngine._build_melody(
            context,
            melody.pattern_name + " Resolve",
            degrees
        )