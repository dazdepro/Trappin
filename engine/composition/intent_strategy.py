"""
engine/composition/intent_strategy.py

Intent-specific musical behaviour.
"""

from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.phrase_intent import PhraseIntent
from engine.variation_engine import VariationEngine


class IntentStrategy:
    """
    Determines how a melody should be treated
    based on its musical intent.
    """

    def apply(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:

        # Introduce:
        # keep the original motif untouched.

        if intent == PhraseIntent.INTRODUCE:
            return melody

        # All other intents currently
        # delegate to the Variation Engine.
        # Future versions will become
        # increasingly specialised.

        return VariationEngine.vary(
            context,
            melody,
            intent
        )