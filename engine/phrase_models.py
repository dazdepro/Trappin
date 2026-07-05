"""
engine/phrase_models.py
"""

from dataclasses import dataclass

from engine.melody_models import Melody


@dataclass(slots=True)
class Phrase:
    """
    Represents a complete musical phrase made up of multiple bars.
    """

    bars: list[Melody]

    total_bars: int

    style_name: str

    structure_name: str = ""