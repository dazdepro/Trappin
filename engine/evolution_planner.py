"""
engine/evolution_planner.py

Plans how a motif should evolve during a phrase.
"""

from dataclasses import dataclass

from engine.composition_context import CompositionContext


@dataclass(slots=True, frozen=True)
class EvolutionPlan:
    """
    Describes how much a motif should evolve.
    """

    variation_count: int

    preserve_identity: bool

    prepare_resolution: bool


class EvolutionPlanner:
    """
    Plans motif evolution across a phrase.
    """

    DEFAULT_MAX_VARIATIONS = 2

    @staticmethod
    def plan(
        context: CompositionContext,
        motif_usage: int,
    ) -> EvolutionPlan:
        """
        Return an evolution plan based on
        motif usage and the selected style
        personality.
        """

        personality = context.personality

        preserve_identity = True

        evolve_gradually = True

        maximum_variations = (
            EvolutionPlanner
            .DEFAULT_MAX_VARIATIONS
        )

        if personality is not None:

            motif = personality.motif

            preserve_identity = (
                motif.preserve_identity
            )

            evolve_gradually = (
                motif.evolve_gradually
            )

            maximum_variations = (
                motif.maximum_variations
            )

        #
        # First appearance
        #

        if motif_usage <= 1:

            variation_count = 0

        #
        # Gradual evolution
        #

        elif evolve_gradually:

            variation_count = min(

                motif_usage - 1,

                maximum_variations,

            )

        #
        # Immediate evolution
        #

        else:

            variation_count = (
                maximum_variations
            )

        return EvolutionPlan(

            variation_count=variation_count,

            preserve_identity=preserve_identity,

            prepare_resolution=(
                motif_usage >
                maximum_variations
            ),

        )