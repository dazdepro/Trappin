"""
engine/style_models.py
"""

from dataclasses import dataclass

from engine.personality_models import (
    StylePersonality,
)


@dataclass(slots=True)
class TempoSettings:
    minimum: int
    preferred: int
    maximum: int


@dataclass(slots=True)
class MelodySettings:
    density: float
    complexity: float
    octave_jump_probability: float
    repetition: float


@dataclass(slots=True)
class RhythmSettings:
    syncopation: float
    triplet_probability: float
    rest_probability: float


@dataclass(slots=True)
class ArpeggioSettings:
    style: str
    speed: str
    octaves: int


@dataclass(slots=True)
class HumanizationSettings:
    timing: float
    velocity: float
    length: float


@dataclass(slots=True)
class CompositionStyle:
    """
    Complete description of a musical style.
    """

    name: str

    description: str

    tempo: TempoSettings

    scale_preferences: list[str]

    melody: MelodySettings

    rhythm: RhythmSettings

    arpeggio: ArpeggioSettings

    humanization: HumanizationSettings

    personality: StylePersonality | None = None