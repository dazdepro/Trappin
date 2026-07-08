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

    def _variation_weights(
        self,
        context: CompositionContext,
        techniques: list[str],
    ) -> list[int]:
        """
        Return variation weights from the
        current style personality.

        Falls back to equal weighting when no
        personality is available.
        """

        personality = context.personality

        if personality is None:

            return [1] * len(
                techniques
            )

        preferences = personality.variation

        mapping = {

            "neighbor":
                preferences.neighbor,

            "passing":
                preferences.passing,

            "repeat":
                preferences.repeat,

            "resolve":
                preferences.resolve,

        }

        return [

            mapping.get(
                technique,
                1
            )

            for technique in techniques

        ]

    def _choose_technique(
        self,
        context: CompositionContext,
        preferred: str,
        available: list[str],
    ) -> str:
        """
        Choose a variation technique while
        avoiding immediate repetition.
        """

        #
        # Preferred choice if it was not used
        # on the previous bar.
        #

        if (
            preferred in available
            and preferred != context.previous_variation
        ):
            return preferred

        #
        # Otherwise choose one of the remaining
        # techniques using the style
        # personality.
        #

        alternatives = [

            technique

            for technique in available

            if technique != context.previous_variation

        ]

        if alternatives:

            weights = self._variation_weights(

                context,

                alternatives,

            )

            return random.choices(

                alternatives,

                weights=weights,

                k=1,

            )[0]

        #
        # Fallback.
        #

        return preferred

    def apply(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:

        decision = MusicalDirector.decide(
            intent
        )

        context.remember_energy(
            decision.energy
        )

        context.remember_tension(
            decision.tension
        )

        #
        # INTRODUCE
        #

        if intent == PhraseIntent.INTRODUCE:

            context.remember_variation(
                "introduce"
            )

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

            technique = self._choose_technique(

                context,

                decision.variation,

                list(
                    techniques.keys()
                ),

            )

            context.remember_variation(
                technique
            )

            return techniques[
                technique
            ](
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

            technique = self._choose_technique(

                context,

                decision.variation,

                list(
                    techniques.keys()
                ),

            )

            context.remember_variation(
                technique
            )

            return techniques[
                technique
            ](
                context,
                melody
            )

        #
        # RESOLVE
        #

        context.remember_variation(
            "resolve"
        )

        return VariationEngine.resolve(
            context,
            melody
        )