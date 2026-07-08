"""
engine/variation_engine.py

Coordinates musical variation techniques.
"""

from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.variation.neighbor import (
    NeighborVariation,
)


class VariationEngine:
    """
    Coordinates all musical variation
    techniques.

    Public methods remain unchanged so the
    rest of the Composition Engine does not
    need to change while the Variation Library
    grows.
    """

    @staticmethod
    def neighbor(
        context: CompositionContext,
        melody: Melody,
    ) -> Melody:
        """
        Apply neighbour-note variation.
        """

        return NeighborVariation.apply(
            context,
            melody,
        )

    @staticmethod
    def repeat(
        context: CompositionContext,
        melody: Melody,
    ) -> Melody:
        """
        Repeat variation.

        Temporary implementation.
        This will be migrated during
        Sprint 22.3.3.
        """

        raise NotImplementedError(
            "RepeatVariation has not been "
            "migrated yet."
        )

    @staticmethod
    def passing(
        context: CompositionContext,
        melody: Melody,
    ) -> Melody:
        """
        Passing-note variation.

        Temporary implementation.
        """

        raise NotImplementedError(
            "PassingVariation has not been "
            "migrated yet."
        )

    @staticmethod
    def resolve(
        context: CompositionContext,
        melody: Melody,
    ) -> Melody:
        """
        Resolution variation.

        Temporary implementation.
        """

        raise NotImplementedError(
            "ResolveVariation has not been "
            "migrated yet."
        )