"""
engine/phrase_intent.py

Defines the musical intent of each phrase section.
"""

from enum import Enum


class PhraseIntent(Enum):

    INTRODUCE = "Introduce"

    DEVELOP = "Develop"

    CONTRAST = "Contrast"

    RESOLVE = "Resolve"