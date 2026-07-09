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

    DEVELOP_TECHNIQUES = {
        "neighbor": VariationEngine.neighbor,
        "repeat": VariationEngine.repeat,
        "passing": VariationEngine.passing,
    }

    CONTRAST_TECHNIQUES = {
        "neighbor": VariationEngine.neighbor,
        "passing": VariationEngine.passing,
    }

    @staticmethod
    def _choose_technique(
        context: CompositionContext,
        preferred: str,
        techniques: dict[str, callable],
    ):
        """
        Choose a variation technique while
        avoiding immediate repetition where
        possible.
        """

        previous = context.previous_variation

        #
        # Use the preferred technique if it
        # wasn't just used.
        #

        if (
            preferred in techniques
            and preferred != previous
        ):
            return preferred, techniques[preferred]

        #
        # Otherwise choose another technique.
        #

        available = [

            name

            for name in techniques

            if name != previous

        ]

        if not available:

            available = list(
                techniques.keys()
            )

        selected = random.choice(
            available
        )

        return (
            selected,
            techniques[selected],
        )

    def apply(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent,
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

            (
                technique_name,
                technique,
            ) = self._choose_technique(

                context,

                decision.variation,

                self.DEVELOP_TECHNIQUES,

            )

            context.remember_variation(
                technique_name
            )

            return technique(
                context,
                melody,
            )

        #
        # CONTRAST
        #

        if intent == PhraseIntent.CONTRAST:

            (
                technique_name,
                technique,
            ) = self._choose_technique(

                context,

                decision.variation,

                self.CONTRAST_TECHNIQUES,

            )

            context.remember_variation(
                technique_name
            )

            return technique(
                context,
                melody,
            )

        #
        # RESOLVE
        #

        context.remember_variation(
            "resolve"
        )

        return VariationEngine.resolve(
            context,
            melody,
        )