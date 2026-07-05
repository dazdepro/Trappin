"""
engine/melody_generator.py
"""

import random

from engine.data_loader import DataLoader
from engine.melody_models import Melody
from engine.music.scales import ScaleEngine
from engine.pattern_loader import PatternLoader
from engine.register_engine import RegisterEngine
from engine.rhythm_selector import RhythmSelector
from engine.velocity_engine import VelocityEngine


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

        rhythm_pattern = RhythmSelector.choose(
            melody_pattern.energy,
            rhythm_patterns
        )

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

            for degree in melody_pattern.degrees

        ]

        register = RegisterEngine.choose(
            self.rules.style_name
        )

        velocities = VelocityEngine.generate(
            melody_pattern.energy,
            len(notes)
        )

        return Melody(

            pattern_name=melody_pattern.name,

            notes=notes,

            degrees=melody_pattern.degrees,

            rhythm_name=rhythm_pattern.name,

            rhythm=rhythm_pattern.beats,

            octave=register.octave,

            velocities=velocities

        )