"""
engine/phrase_structure_loader.py
"""

import json

from engine.config import config
from engine.phrase_structure_models import PhraseStructure


class PhraseStructureLoader:

    @staticmethod
    def load(style_name: str):

        path = (
            config.STYLES
            / style_name
            / "phrase_structures.json"
        )

        with open(path, "r") as file:

            data = json.load(file)

        return [

            PhraseStructure(**structure)

            for structure in data["structures"]

        ]