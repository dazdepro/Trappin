"""
engine/phrase_builder.py
"""

from engine.composition_context import CompositionContext
from engine.melody_generator import MelodyGenerator
from engine.phrase_models import Phrase
from engine.phrase_structure_engine import PhraseStructureEngine
from engine.variation_engine import VariationEngine


class PhraseBuilder:

    def __init__(self, rules):

        self.rules = rules

        self.context = CompositionContext(
            rules=rules
        )

        self.generator = MelodyGenerator(rules)

    def build(self):

        structure = PhraseStructureEngine.choose(
            self.rules.style_name
        )

        bars = []

        for section in structure.bars:

            # First appearance of this section
            if section not in self.context.motifs:

                melody = self.generator.generate(
                    exclude_patterns=self.context.used_patterns
                )

                self.context.motifs[section] = melody

                self.context.motif_usage[section] = 1

                self.context.used_patterns.append(
                    melody.pattern_name
                )

                bars.append(melody)

            # Repeated appearance of this section
            else:

                self.context.motif_usage[section] += 1

                variation = VariationEngine.vary(

                    self.context,

                    self.context.motifs[section]

                )

                bars.append(variation)

        return Phrase(

            bars=bars,

            total_bars=len(bars),

            style_name=self.rules.style_name,

            structure_name=structure.name

        )