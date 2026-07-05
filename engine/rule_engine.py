"""
engine/rule_engine.py

Creates Generation Rules by combining
Generator Settings with Composition Styles.
"""

from engine.rule_models import (
    ArpeggioRules,
    GenerationRules,
    HumanizationRules,
    MelodyRules,
    RhythmRules,
)


class RuleEngine:

    @staticmethod
    def build(settings, style):

        return GenerationRules(

            style_name=style.name,

            root_note=settings.root_note,

            scale=settings.scale,

            tempo=style.tempo.preferred
            if settings.sync_to_daw is False
            else settings.tempo,

            bars=settings.bars,

            melody=MelodyRules(

                density=style.melody.density,

                complexity=style.melody.complexity,

                repetition=style.melody.repetition,

                octave_jump_probability=(
                    style.melody.octave_jump_probability
                ),
            ),

            rhythm=RhythmRules(

                syncopation=style.rhythm.syncopation,

                triplet_probability=(
                    style.rhythm.triplet_probability
                ),

                rest_probability=(
                    style.rhythm.rest_probability
                ),
            ),

            arpeggio=ArpeggioRules(

                style=style.arpeggio.style,

                speed=style.arpeggio.speed,

                octaves=style.arpeggio.octaves,
            ),

            humanization=HumanizationRules(

                timing=style.humanization.timing,

                velocity=style.humanization.velocity,

                length=style.humanization.length,
            ),
        )