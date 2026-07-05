"""
engine/settings.py

Application settings used by the Trappin engine.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class GeneratorSettings:
    """
    Stores all generator settings.
    """

    root_note: str = "C"

    scale: str = "Minor"

    mood: str = "Dark"

    instrument: str = "Bell"

    bars: int = 4

    tempo: int = 140

    speed: str = "Medium"

    sync_to_daw: bool = False

    complexity: float = 0.65

    density: float = 0.55

    swing: float = 0.12

    human_feel: bool = True

    bass_enabled: bool = True

    counter_melody: bool = False

    arpeggio_style: str = "Trap Lead"

    arpeggio_intensity: float = 0.65

    seed: int = 12345
    style: str = "Atlanta"