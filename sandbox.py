"""
sandbox.py

Development sandbox for testing Trappin.
"""

from engine.midi_writer import MidiWriter
from engine.phrase_builder import PhraseBuilder
from engine.rule_engine import RuleEngine
from engine.settings import GeneratorSettings
from engine.style_loader import StyleLoader


def format_rhythm(rhythm: list[float]) -> str:
    """
    Format beat positions for display.
    """

    return "  ".join(f"{beat:.1f}" for beat in rhythm)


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

        print(f"Rhythm  : {bar.melody.rhythm_name}")

        print("Degrees :", bar.melody.degrees)

        print("Beats   :", format_rhythm(bar.melody.rhythm))

        print("Notes   :", "  ".join(bar.melody.notes))

        print()

    output_path = MidiWriter.write_phrase(
        phrase=phrase,
        tempo=rules.tempo
    )

    print("--------------------------------")
    print("MIDI export completed")
    print(f"Saved to: {output_path}")
    print("--------------------------------")


if __name__ == "__main__":
    main()