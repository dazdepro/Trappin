"""
engine/phrase_structure_engine.py
"""

import random

from engine.phrase_structure_loader import PhraseStructureLoader


class PhraseStructureEngine:

    @staticmethod
    def choose(style_name):

        structures = PhraseStructureLoader.load(
            style_name
        )

        return random.choices(

            structures,

            weights=[s.weight for s in structures],

            k=1

        )[0]