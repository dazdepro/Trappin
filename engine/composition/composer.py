"""
engine/composition/composer.py

The Composer is responsible for selecting and applying
musical behaviours during composition.

Version 0.9

Current responsibility:
    Delegate variation requests.

Future responsibilities:
    - Strategy selection
    - Phrase development
    - Energy control
    - Rhythm decisions
    - Harmonic movement
"""

from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.phrase_intent import PhraseIntent
from engine.variation_engine import VariationEngine


class Composer:
    """
    Central musical decision maker.

    At the moment it simply delegates to the
    Variation Engine.

    Future versions will select different
    composition strategies.
    """

    def vary(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:

        return VariationEngine.vary(
            context,
            melody,
            intent
        )