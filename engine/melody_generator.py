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

    def generate(self, exclude_patterns=None) -> Melody:

        if exclude_patterns is None:
            exclude_patterns = []

        # Load all melody patterns for the selected style
        patterns = PatternLoader.load_melody_patterns(
            self.rules.style_name
        )

        # Remove excluded patterns
        available_patterns = [

            pattern

            for pattern in patterns

            if pattern.name not in exclude_patterns

        ]

        # If every pattern has been excluded,
        # allow them all again.
        if not available_patterns:

            available_patterns = patterns

        # Choose one pattern using weights
        pattern = random.choices(

            available_patterns,

            weights=[p.weight for p in available_patterns],

            k=1

        )[0]

        # Load available scales
        scales = DataLoader.load_scales()

        selected_scale = next(

            scale

            for scale in scales

            if scale.name == self.rules.scale

        )

        # Build notes for the selected key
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