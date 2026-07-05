"""
sandbox.py

Development sandbox for testing Trappin.
"""

from engine.settings import GeneratorSettings
from engine.style_loader import StyleLoader
from engine.rule_engine import RuleEngine
from engine.phrase_builder import PhraseBuilder


def main():

    settings = GeneratorSettings(
        root_note="F#",
        scale="Minor",
        style="Atlanta"
    )

    style = StyleLoader.load(settings.style)

    rules = RuleEngine.build(
        settings,
        style
    )

    phrase = PhraseBuilder(rules).build()

    print("\n==============================")
    print("         TRAPPIN")
    print("==============================\n")

    print(f"Style      : {rules.style_name}")
    print(f"Key        : {rules.root_note} {rules.scale}")
    print(f"Tempo      : {rules.tempo} BPM")
    print(f"Structure  : {phrase.structure_name}")
    print()

    for index, bar in enumerate(phrase.bars, start=1):

        print(f"Bar {index}")

        print(f"Intent  : {bar.intent.value}")

        print(f"Pattern : {bar.melody.pattern_name}")

        print("Degrees :", bar.melody.degrees)

        print("Notes   :", "  ".join(bar.melody.notes))

        print()


if __name__ == "__main__":
    main()