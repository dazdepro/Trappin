"""
engine/composition/composer.py

Central musical decision maker.
"""

from engine.composition.intent_strategy import IntentStrategy
from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.phrase_intent import PhraseIntent


class Composer:
    """
    Coordinates musical decisions.
    """

    def __init__(self):

        self.intent_strategy = IntentStrategy()

    def compose(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:

        return self.intent_strategy.apply(
            context,
            melody,
            intent
        )