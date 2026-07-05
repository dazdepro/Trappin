"""
Loads melody patterns from Composition Packs.
"""

import json

from engine.config import config
from engine.pattern_models import MelodyPattern


class PatternLoader:

    @staticmethod
    def load_melody_patterns(style_name: str) -> list[MelodyPattern]:

        file = (
            config.STYLES
            / style_name
            / "melody_patterns.json"
        )

        with file.open("r", encoding="utf-8") as f:
            data = json.load(f)

        return [
            MelodyPattern(**pattern)
            for pattern in data["patterns"]
        ]