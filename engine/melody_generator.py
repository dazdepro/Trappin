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

    def generate(self) -> Melody:

        patterns = PatternLoader.load_melody_patterns(
            self.rules.style_name
        )

        pattern = random.choices(
    patterns,
    weights=[p.weight for p in patterns],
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

            scale_notes[degree - 1]

            for degree in pattern.degrees

        ]

        return Melody(

            pattern_name=pattern.name,

            notes=notes,

            degrees=pattern.degrees

        )