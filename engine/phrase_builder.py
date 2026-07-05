"""
engine/phrase_builder.py
"""

from engine.melody_generator import MelodyGenerator
from engine.phrase_models import Phrase
from engine.phrase_structure_engine import PhraseStructureEngine
from engine.variation_engine import VariationEngine


class PhraseBuilder:

    def __init__(self, rules):

        self.rules = rules
        self.generator = MelodyGenerator(rules)

    def build(self):

        # Choose phrase structure (AABA, ABAB, etc.)
        structure = PhraseStructureEngine.choose(
            self.rules.style_name
        )

        motifs = {}

        motif_usage = {}

        used_patterns = []

        bars = []

        for section in structure.bars:

            # First time we see this section
            if section not in motifs:

                melody = self.generator.generate(
                    exclude_patterns=used_patterns
                )

                motifs[section] = melody

                motif_usage[section] = 1

                used_patterns.append(
                    melody.pattern_name
                )

                bars.append(melody)

            else:

                motif_usage[section] += 1

                variation = VariationEngine.vary(
                    motifs[section]
                )

                bars.append(variation)

        return Phrase(

            bars=bars,

            total_bars=len(bars),

            style_name=self.rules.style_name,

            structure_name=structure.name

        )