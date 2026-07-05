"""
Loads reusable musical patterns from Composition Packs.
"""

import json

from engine.config import config
from engine.pattern_models import (
    MelodyPattern,
    RhythmPattern,
)


class PatternLoader:

    @staticmethod
    def _load_json(style_name: str, filename: str):

        file = (
            config.STYLES
            / style_name
            / filename
        )

        with file.open("r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def load_melody_patterns(
        style_name: str
    ) -> list[MelodyPattern]:

        data = PatternLoader._load_json(
            style_name,
            "melody_patterns.json"
        )

        return [

            MelodyPattern(**pattern)

            for pattern in data["patterns"]

        ]

    @staticmethod
    def load_rhythm_patterns(
        style_name: str
    ) -> list[RhythmPattern]:

        data = PatternLoader._load_json(
            style_name,
            "rhythm_patterns.json"
        )

        return [

            RhythmPattern(**pattern)

            for pattern in data

        ]