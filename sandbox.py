"""
sandbox.py

Development sandbox for testing Trappin.
"""

from engine.settings import GeneratorSettings
from engine.style_loader import StyleLoader
from engine.rule_engine import RuleEngine
from engine.phrase_builder import PhraseBuilder


def main():

    # User Settings
    settings = GeneratorSettings(
        root_note="F#",
        scale="Minor",
        style="Atlanta"
    )

    # Load Composition Style
    style = StyleLoader.load(settings.style)

    # Build Generation Rules
    rules = RuleEngine.build(
        settings,
        style
    )

    # Build Phrase
    phrase = PhraseBuilder(rules).build()

    # Display Results
    print("\n==============================")
    print("         TRAPPIN")
    print("==============================\n")

    print(f"Style      : {rules.style_name}")
    print(f"Key        : {rules.root_note} {rules.scale}")
    print(f"Tempo      : {rules.tempo} BPM")

    # Display phrase structure if available
    if hasattr(phrase, "structure_name"):
        print(f"Structure  : {phrase.structure_name}")

    print()

    for index, bar in enumerate(phrase.bars, start=1):

        print(f"Bar {index}")

        print(f"Pattern : {bar.pattern_name}")

        print("Degrees :", bar.degrees)

        print("Notes   :", "  ".join(bar.notes))

        print()


if __name__ == "__main__":
    main()