"""
engine/melody_generator.py
"""

import random

from engine.data_loader import DataLoader
from engine.melody_models import Melody
from engine.music.scales import ScaleEngine
from engine.pattern_loader import PatternLoader


class MelodyGenerator:

    def __init__(self, rules):

        self.rules = rules

    def generate(
        self,
        exclude_patterns=None
    ) -> Melody:

        if exclude_patterns is None:
            exclude_patterns = []

        melody_patterns = PatternLoader.load_melody_patterns(
            self.rules.style_name
        )

        available_patterns = [

            pattern

            for pattern in melody_patterns

            if pattern.name not in exclude_patterns

        ]

        if not available_patterns:

            available_patterns = melody_patterns

        melody_pattern = random.choices(

            available_patterns,

            weights=[p.weight for p in available_patterns],

            k=1

        )[0]

        rhythm_patterns = PatternLoader.load_rhythm_patterns(
            self.rules.style_name
        )

        rhythm_pattern = random.choices(

            rhythm_patterns,

            weights=[p.weight for p in rhythm_patterns],

            k=1

        )[0]

        scales = DataLoader.load_scales()

        selected_scale = next(

            scale

            for scale in scales

            if scale.name == self.rules.scale

        )

        scale_notes = ScaleEngine.build_scale(

            self.rules.root_note,

            selected_scale

        )

        notes = [

            scale_notes[d - 1]

            for d in melody_pattern.degrees

        ]

        return Melody(

            pattern_name=melody_pattern.name,

            notes=notes,

            degrees=melody_pattern.degrees,

            rhythm_name=rhythm_pattern.name,

            rhythm=rhythm_pattern.beats

        )