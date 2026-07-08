"""
sandbox_batch.py

Developer tool for generating large batches of
Trappin phrases for musical evaluation.

Unlike sandbox.py, this script focuses on
quantity rather than detailed inspection.
"""

from pathlib import Path

from engine.midi_writer import MidiWriter
from engine.phrase_builder import PhraseBuilder
from engine.rule_engine import RuleEngine
from engine.settings import GeneratorSettings
from engine.style_loader import StyleLoader


# ==========================================
# Batch Configuration
# ==========================================

NUMBER_OF_PHRASES = 100

STYLE = "Atlanta"

ROOT_NOTE = "F#"

SCALE = "Minor"

OUTPUT_DIRECTORY = Path("output/batch")


def build_settings() -> GeneratorSettings:
    """
    Build generator settings used for the
    entire evaluation batch.
    """

    return GeneratorSettings(

        root_note=ROOT_NOTE,

        scale=SCALE,

        style=STYLE,

    )


def generate_phrase(settings: GeneratorSettings):
    """
    Generate a single phrase.
    """

    style = StyleLoader.load(
        settings.style
    )

    rules = RuleEngine.build(
        settings,
        style
    )

    phrase = PhraseBuilder(
        rules
    ).build()

    return phrase, rules


def main():

    OUTPUT_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True
    )

    settings = build_settings()

    print()
    print("==============================")
    print("     TRAPPIN BATCH MODE")
    print("==============================")
    print()

    print(f"Style      : {STYLE}")
    print(f"Key        : {ROOT_NOTE} {SCALE}")
    print(f"Phrases    : {NUMBER_OF_PHRASES}")
    print(f"Output     : {OUTPUT_DIRECTORY}")
    print()

    for index in range(
        1,
        NUMBER_OF_PHRASES + 1
    ):

        phrase, rules = generate_phrase(
            settings
        )

        output_file = (
            OUTPUT_DIRECTORY
            /
            f"phrase_{index:03d}.mid"
        )

        MidiWriter.write_phrase(

            phrase=phrase,

            tempo=rules.tempo,

            output_file=str(output_file)

        )

        print(

            f"[{index:03d}/{NUMBER_OF_PHRASES}] "

            f"{phrase.structure_name:<6} "

            f"{output_file.name}"

        )

    print()
    print("--------------------------------")
    print("Batch generation complete.")
    print(f"Generated : {NUMBER_OF_PHRASES}")
    print(f"Saved to  : {OUTPUT_DIRECTORY.resolve()}")
    print("--------------------------------")


if __name__ == "__main__":
    main()