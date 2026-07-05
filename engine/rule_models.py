"""
engine/rule_models.py

Rule models used during music generation.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MelodyRules:
    density: float
    complexity: float
    repetition: float
    octave_jump_probability: float


@dataclass(slots=True)
class RhythmRules:
    syncopation: float
    triplet_probability: float
    rest_probability: float


@dataclass(slots=True)
class ArpeggioRules:
    style: str
    speed: str
    octaves: int


@dataclass(slots=True)
class HumanizationRules:
    timing: float
    velocity: float
    length: float


@dataclass(slots=True)
class GenerationRules:

    style_name: str

    root_note: str

    scale: str

    tempo: int

    bars: int

    melody: MelodyRules

    rhythm: RhythmRules

    arpeggio: ArpeggioRules

    humanization: HumanizationRules