"""
engine/composition_context.py

Shared musical context used by every engine.
"""

from dataclasses import dataclass
from dataclasses import field

from engine.personality_models import (
    StylePersonality,
)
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
    # Style personality
    #

    personality: StylePersonality | None = None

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

    energy_history: list[int] = field(
        default_factory=list
    )

    tension_history: list[str] = field(
        default_factory=list
    )

    def remember_variation(
        self,
        variation: str
    ) -> None:

        self.variation_history.append(
            variation
        )

    def remember_energy(
        self,
        energy: int
    ) -> None:

        self.energy_history.append(
            energy
        )

    def remember_tension(
        self,
        tension: str
    ) -> None:

        self.tension_history.append(
            tension
        )

    @property
    def previous_variation(
        self,
    ) -> str | None:

        if not self.variation_history:
            return None

        return self.variation_history[-1]

    @property
    def previous_energy(
        self,
    ) -> int | None:

        if not self.energy_history:
            return None

        return self.energy_history[-1]

    @property
    def previous_tension(
        self,
    ) -> str | None:

        if not self.tension_history:
            return None

        return self.tension_history[-1]