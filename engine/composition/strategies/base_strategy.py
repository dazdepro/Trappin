"""
engine/composition/strategies/base_strategy.py
"""

from abc import ABC, abstractmethod

from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.phrase_intent import PhraseIntent


class BaseStrategy(ABC):
    """
    Base class for all composition strategies.
    """

    @abstractmethod
    def apply(
        self,
        context: CompositionContext,
        melody: Melody,
        intent: PhraseIntent
    ) -> Melody:
        """
        Apply a musical strategy.

        Returns
        -------
        Melody
        """
        raise NotImplementedError