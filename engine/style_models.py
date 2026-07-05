from dataclasses import dataclass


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
    name: str
    description: str

    tempo: TempoSettings

    scale_preferences: list[str]

    melody: MelodySettings

    rhythm: RhythmSettings

    arpeggio: ArpeggioSettings

    humanization: HumanizationSettings