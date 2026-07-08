"""
engine/personality_models.py

Models describing how a musical style behaves.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class VariationPreferences:
    """
    Preferred variation techniques.

    Values represent relative weights.
    """

    neighbor: int

    passing: int

    repeat: int

    resolve: int


@dataclass(slots=True, frozen=True)
class PhraseBehaviour:
    """
    Defines how a style develops phrases.
    """

    question_answer: bool

    avoid_repetition: bool

    gradual_development: bool


@dataclass(slots=True, frozen=True)
class MotifBehaviour:
    """
    Defines how motifs evolve.
    """

    preserve_identity: bool

    evolve_gradually: bool

    maximum_variations: int


@dataclass(slots=True, frozen=True)
class EnergyBehaviour:
    """
    Phrase energy profile.

    Values range from 0–100.
    """

    introduce: int

    develop: int

    contrast: int

    resolve: int


@dataclass(slots=True, frozen=True)
class StylePersonality:
    """
    Complete compositional personality
    for a musical style.
    """

    variation: VariationPreferences

    phrase: PhraseBehaviour

    motif: MotifBehaviour

    energy: EnergyBehaviour