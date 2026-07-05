"""
engine/phrase_structure_models.py
"""

from dataclasses import dataclass


@dataclass(slots=True)
class PhraseStructure:

    name: str

    bars: list[str]

    weight: int