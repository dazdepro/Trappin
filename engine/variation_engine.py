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
        original: Melody,
        pattern_name: str,
        degrees: list[int]
    ) -> Melody:

        scale_notes = VariationEngine._scale_notes(
            context
        )

        notes = [
            scale_notes[degree - 1]
            for degree in degrees
        ]

        return Melody(
            pattern_name=pattern_name,
            notes=notes,
            degrees=degrees,
            rhythm_name=original.rhythm_name,
            rhythm=original.rhythm.copy(),
            octave=original.octave,
            velocities=original.velocities.copy(),
        )

    @staticmethod
    def _choose_note_index(
        context: CompositionContext,
        length: int,
    ) -> int:

        if length <= 1:
            return 0

        #
        # Build energy:
        # prefer later notes.
        #

        previous = context.previous_tension

        if previous == "build":

            return random.choices(

                population=list(range(length)),

                weights=[
                    i + 1
                    for i in range(length)
                ],

                k=1,

            )[0]

        #
        # Release:
        # prefer earlier notes.
        #

        if previous == "release":

            return random.choices(

                population=list(range(length)),

                weights=list(
                    reversed(
                        range(
                            1,
                            length + 1
                        )
                    )
                ),

                k=1,

            )[0]

        #
        # Default behaviour.
        #

        return random.randint(
            0,
            length - 1
        )

    @staticmethod
    def neighbor(
        context: CompositionContext,
        melody: Melody,
    ) -> Melody:

        degrees = melody.degrees.copy()

        index = VariationEngine._choose_note_index(
            context,
            len(degrees),
        )

        current = degrees[index]

        neighbours = []

        if current > 1:
            neighbours.append(current - 1)

        if current < 7:
            neighbours.append(current + 1)

        if neighbours:
            degrees[index] = random.choice(
                neighbours
            )

        return VariationEngine._build_melody(
            context,
            melody,
            melody.pattern_name + " Variation",
            degrees,
        )

    @staticmethod
    def repeat(
        context: CompositionContext,
        melody: Melody,
    ) -> Melody:

        degrees = melody.degrees.copy()

        if len(degrees) > 1:

            index = VariationEngine._choose_note_index(
                context,
                len(degrees),
            )

            if index > 0:
                degrees[index] = degrees[index - 1]

        return VariationEngine._build_melody(
            context,
            melody,
            melody.pattern_name + " Repeat",
            degrees,
        )

    @staticmethod
    def passing(
        context: CompositionContext,
        melody: Melody,
    ) -> Melody:

        degrees = melody.degrees.copy()

        index = VariationEngine._choose_note_index(
            context,
            len(degrees),
        )

        current = degrees[index]

        if current < 7:
            degrees[index] += 1
        elif current > 1:
            degrees[index] -= 1

        return VariationEngine._build_melody(
            context,
            melody,
            melody.pattern_name + " Passing",
            degrees,
        )

    @staticmethod
    def resolve(
        context: CompositionContext,
        melody: Melody,
    ) -> Melody:

        degrees = melody.degrees.copy()

        last = degrees[-1]

        if last in (1, 5):
            target = last
        elif last in (2, 7):
            target = 1
        elif last == 3:
            target = 3
        elif last == 4:
            target = 5
        elif last == 6:
            target = 5
        else:
            target = 1

        degrees[-1] = target

        return VariationEngine._build_melody(
            context,
            melody,
            melody.pattern_name + " Resolve",
            degrees,
        )