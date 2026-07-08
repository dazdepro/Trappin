"""
engine/composition_context.py

Shared musical context used by every engine.
"""

from dataclasses import dataclass
from dataclasses import field

from engine.rule_models import GenerationRules


@dataclass(slots=True)
class CompositionContext:
    """
    Shared state used during the composition
    process.

    This object provides phrase-level memory
    so musical decisions can consider what
    has already happened.
    """

    rules: GenerationRules

    #
    # Existing composition state
    #

    used_patterns: list[str] = field(
        default_factory=list
    )

    motifs: dict = field(
        default_factory=dict
    )

    motif_usage: dict = field(
        default_factory=dict
    )

    random_seed: int | None = None

    #
    # Phrase memory
    #

    variation_history: list[str] = field(
        default_factory=list
    )

    energy_history: list[str] = field(
        default_factory=list
    )

    tension_history: list[str] = field(
        default_factory=list
    )

    def remember_variation(
        self,
        variation: str
    ) -> None:
        """
        Store a variation technique.
        """

        self.variation_history.append(
            variation
        )

    def remember_energy(
        self,
        energy: str
    ) -> None:
        """
        Store the selected energy level.
        """

        self.energy_history.append(
            energy
        )

    def remember_tension(
        self,
        tension: str
    ) -> None:
        """
        Store the selected tension level.
        """

        self.tension_history.append(
            tension
        )

    @property
    def previous_variation(
        self,
    ) -> str | None:
        """
        Return the previous variation.
        """

        if not self.variation_history:

            return None

        return self.variation_history[-1]

    @property
    def previous_energy(
        self,
    ) -> str | None:
        """
        Return the previous energy level.
        """

        if not self.energy_history:

            return None

        return self.energy_history[-1]

    @property
    def previous_tension(
        self,
    ) -> str | None:
        """
        Return the previous tension level.
        """

        if not self.tension_history:

            return None

        return self.tension_history[-1]