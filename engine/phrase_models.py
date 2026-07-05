"""
engine/phrase_models.py
"""

from dataclasses import dataclass

from engine.melody_models import Melody
from engine.phrase_intent import PhraseIntent


@dataclass(slots=True)
class PhraseBar:

    melody: Melody

    intent: PhraseIntent


@dataclass(slots=True)
class Phrase:

    bars: list[PhraseBar]

    total_bars: int

    style_name: str

    structure_name: str