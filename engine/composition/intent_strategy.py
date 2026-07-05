"""
engine/composition/intent_strategy.py

Intent-specific musical behaviour.
"""

import random

from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.phrase_intent import PhraseIntent
from engine.variation_engine import VariationEngine


class IntentStrategy:

    def apply(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:

        # INTRODUCE
        if intent == PhraseIntent.INTRODUCE:
            return melody

        # DEVELOP
        if intent == PhraseIntent.DEVELOP:

            technique = random.choices(

                population=[
                    "neighbor",
                    "repeat",
                    "passing"
                ],

                weights=[
                    60,
                    25,
                    15
                ],

                k=1

            )[0]

            if technique == "neighbor":
                return VariationEngine.neighbor(
                    context,
                    melody
                )

            if technique == "repeat":
                return VariationEngine.repeat(
                    context,
                    melody
                )

            return VariationEngine.passing(
                context,
                melody
            )

        # CONTRAST
        if intent == PhraseIntent.CONTRAST:

            return VariationEngine.neighbor(
                context,
                melody
            )

        # RESOLVE
        return VariationEngine.resolve(
            context,
            melody
        )