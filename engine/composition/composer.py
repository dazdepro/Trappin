"""
engine/composition/composer.py

Central musical decision maker.
"""

from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.phrase_intent import PhraseIntent
from engine.variation_engine import VariationEngine


class Composer:
    """
    The Composer is responsible for musical decisions.

    PhraseBuilder should never communicate directly
    with VariationEngine.

    Future versions will:
        - Select composition strategies
        - Control musical energy
        - Shape phrase development
        - Coordinate rhythm and harmony
    """

    def compose(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:
        """
        Compose the next version of a melody.

        For Version 0.9 this simply delegates to the
        Variation Engine.

        Later this method will select different
        musical strategies before applying them.
        """

        return VariationEngine.vary(
            context,
            melody,
            intent
        )