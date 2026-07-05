"""
engine/phrase_builder.py
"""

from engine.melody_generator import MelodyGenerator
from engine.phrase_models import Phrase
from engine.phrase_structure_engine import PhraseStructureEngine


class PhraseBuilder:

    def __init__(self, rules):

        self.rules = rules
        self.generator = MelodyGenerator(rules)

    def build(self):

        # Choose a phrase structure (AABA, ABAB, etc.)
        structure = PhraseStructureEngine.choose(
            self.rules.style_name
        )

        # Dictionary to remember generated motifs
        motifs = {}

        bars = []

        for section in structure.bars:

            # Generate this motif only once
            if section not in motifs:

                motifs[section] = self.generator.generate()

            # Reuse the motif
            bars.append(
                motifs[section]
            )

        return Phrase(

    bars=bars,

    total_bars=len(bars),

    style_name=self.rules.style_name,

    structure_name=structure.name

)