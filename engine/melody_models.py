"""
engine/melody_models.py
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Melody:

    pattern_name: str

    notes: list[str]

    degrees: list[int]