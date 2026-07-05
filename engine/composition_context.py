"""
engine/composition_context.py

Shared musical context used by every engine.
"""

from dataclasses import dataclass, field

from engine.rule_models import GenerationRules


@dataclass(slots=True)
class CompositionContext:
    """
    Shared state used during the composition process.
    """

    rules: GenerationRules

    used_patterns: list[str] = field(default_factory=list)

    motifs: dict = field(default_factory=dict)

    motif_usage: dict = field(default_factory=dict)

    random_seed: int | None = None