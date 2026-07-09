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

    ENERGY_TECHNIQUES = {

        "low": [
            "repeat",
            "neighbor",
        ],

        "medium": [
            "neighbor",
            "repeat",
            "passing",
        ],

        "high": [
            "passing",
            "neighbor",
            "repeat",
        ],

    }

    TECHNIQUES = {

        "neighbor": VariationEngine.neighbor,

        "repeat": VariationEngine.repeat,

        "passing": VariationEngine.passing,

    }

    def apply(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent,
    ) -> Melody:

        decision = MusicalDirector.decide(
            intent,
            context.rules.style_name,
        )

        if intent == PhraseIntent.INTRODUCE:

            return melody

        if intent == PhraseIntent.RESOLVE:

            context.remember_variation(
                "resolve"
            )

            return VariationEngine.resolve(
                context,
                melody,
            )

        candidates = self.ENERGY_TECHNIQUES.get(
            decision.energy,
            self.ENERGY_TECHNIQUES["medium"],
        )

        previous = context.previous_variation

        available = [

            name

            for name in candidates

            if name != previous

        ]

        if not available:

            available = candidates

        technique_name = random.choice(
            available
        )

        context.remember_variation(
            technique_name
        )

        technique = self.TECHNIQUES[
            technique_name
        ]

        return technique(
            context,
            melody,
        )