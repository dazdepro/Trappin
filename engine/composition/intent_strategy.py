"""
engine/composition/intent_strategy.py

Intent-specific musical behaviour.
"""

import random

from engine.composition.musical_director import (
    MusicalDirector,
)
from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.phrase_intent import PhraseIntent
from engine.variation_engine import VariationEngine


class IntentStrategy:
    """
    Applies musical behaviour based on the
    current phrase intent.
    """

    def apply(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:
        """
        Apply an appropriate musical variation
        based on phrase intent.
        """

        decision = MusicalDirector.decide(
            intent
        )

        #
        # INTRODUCE
        #

        if intent == PhraseIntent.INTRODUCE:

            return melody

        #
        # DEVELOP
        #

        if intent == PhraseIntent.DEVELOP:

            techniques = {

                "neighbor":
                    VariationEngine.neighbor,

                "repeat":
                    VariationEngine.repeat,

                "passing":
                    VariationEngine.passing,

            }

            preferred = techniques.get(
                decision.variation
            )

            if preferred is not None:

                return preferred(
                    context,
                    melody
                )

            return random.choice(
                list(techniques.values())
            )(
                context,
                melody
            )

        #
        # CONTRAST
        #

        if intent == PhraseIntent.CONTRAST:

            techniques = {

                "neighbor":
                    VariationEngine.neighbor,

                "passing":
                    VariationEngine.passing,

            }

            preferred = techniques.get(
                decision.variation
            )

            if preferred is not None:

                return preferred(
                    context,
                    melody
                )

            return VariationEngine.neighbor(
                context,
                melody
            )

        #
        # RESOLVE
        #

        return VariationEngine.resolve(
            context,
            melody
        )