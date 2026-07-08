"""
engine/phrase_builder.py
"""

from engine.composition.composer import Composer
from engine.composition_context import CompositionContext
from engine.melody_generator import MelodyGenerator
from engine.phrase_intent import PhraseIntent
from engine.phrase_models import Phrase, PhraseBar
from engine.phrase_structure_engine import PhraseStructureEngine
from engine.style_loader import StyleLoader


class PhraseBuilder:

    def __init__(self, rules):

        self.rules = rules

        style = StyleLoader.load(
            rules.style_name
        )

        self.context = CompositionContext(

            rules=rules,

            personality=style.personality,

        )

        self.generator = MelodyGenerator(
            rules
        )

        self.composer = Composer()

    def _intent_for_bar(
        self,
        index,
        total_bars
    ):

        if index == 0:
            return PhraseIntent.INTRODUCE

        if index == total_bars - 1:
            return PhraseIntent.RESOLVE

        if index == total_bars // 2:
            return PhraseIntent.CONTRAST

        return PhraseIntent.DEVELOP

    def build(self):

        structure = PhraseStructureEngine.choose(
            self.rules.style_name
        )

        bars = []

        total_bars = len(
            structure.bars
        )

        for index, section in enumerate(
            structure.bars
        ):

            intent = self._intent_for_bar(
                index,
                total_bars
            )

            if section not in self.context.motifs:

                melody = self.generator.generate(
                    exclude_patterns=self.context.used_patterns
                )

                self.context.motifs[
                    section
                ] = melody

                self.context.motif_usage[
                    section
                ] = 1

                self.context.used_patterns.append(
                    melody.pattern_name
                )

            else:

                self.context.motif_usage[
                    section
                ] += 1

                melody = self.composer.compose(
                    self.context,
                    self.context.motifs[
                        section
                    ],
                    intent
                )

            bars.append(

                PhraseBar(

                    melody=melody,

                    intent=intent

                )

            )

        return Phrase(

            bars=bars,

            total_bars=total_bars,

            style_name=self.rules.style_name,

            structure_name=structure.name

        )