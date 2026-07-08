"""
engine/composition/evolution_planner.py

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

    @staticmethod
    def plan(
        context: CompositionContext,
        motif_usage: int,
    ) -> EvolutionPlan:
        """
        Return an evolution plan based on how
        many times the motif has appeared.
        """

        personality = context.personality

        preserve_identity = True

        if personality is not None:

            preserve_identity = (
                personality
                .motif
                .preserve_identity
            )

        #
        # First appearance
        #

        if motif_usage <= 1:

            return EvolutionPlan(

                variation_count=0,

                preserve_identity=preserve_identity,

                prepare_resolution=False,

            )

        #
        # Second appearance
        #

        if motif_usage == 2:

            return EvolutionPlan(

                variation_count=1,

                preserve_identity=preserve_identity,

                prepare_resolution=False,

            )

        #
        # Third appearance
        #

        if motif_usage == 3:

            return EvolutionPlan(

                variation_count=2,

                preserve_identity=preserve_identity,

                prepare_resolution=False,

            )

        #
        # Final appearances
        #

        return EvolutionPlan(

            variation_count=2,

            preserve_identity=preserve_identity,

            prepare_resolution=True,

        )