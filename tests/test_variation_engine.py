from engine.composition_context import CompositionContext
from engine.melody_models import Melody
from engine.rule_models import (
    ArpeggioRules,
    GenerationRules,
    HumanizationRules,
    MelodyRules,
    RhythmRules,
)
from engine.variation_engine import VariationEngine


def make_context():

    rules = GenerationRules(

        style_name="Atlanta",

        root_note="C",

        scale="Major",

        tempo=140,

        bars=4,

        melody=MelodyRules(
            density=0.5,
            complexity=0.5,
            repetition=0.5,
            octave_jump_probability=0.2,
        ),

        rhythm=RhythmRules(
            syncopation=0.5,
            triplet_probability=0.0,
            rest_probability=0.0,
        ),

        arpeggio=ArpeggioRules(
            style="Up",
            speed="1/8",
            octaves=1,
        ),

        humanization=HumanizationRules(
            timing=0.0,
            velocity=0.0,
            length=0.0,
        ),

    )

    return CompositionContext(
        rules=rules
    )


def make_melody():

    return Melody(

        pattern_name="Test",

        notes=[
            "C",
            "E",
            "G",
            "E",
        ],

        degrees=[
            1,
            3,
            5,
            3,
        ],

        rhythm_name="Straight",

        rhythm=[
            0.0,
            1.0,
            2.0,
            3.0,
        ],

        octave=4,

        velocities=[
            90,
            90,
            90,
            90,
        ],

    )


def test_neighbor_preserves_length():

    context = make_context()

    melody = make_melody()

    varied = VariationEngine.neighbor(
        context,
        melody,
    )

    assert len(varied.notes) == len(
        melody.notes
    )

    assert len(varied.degrees) == len(
        melody.degrees
    )


def test_repeat_preserves_rhythm():

    context = make_context()

    melody = make_melody()

    varied = VariationEngine.repeat(
        context,
        melody,
    )

    assert varied.rhythm == melody.rhythm


def test_resolve_ends_on_stable_degree():

    context = make_context()

    melody = make_melody()

    varied = VariationEngine.resolve(
        context,
        melody,
    )

    assert varied.degrees[-1] in (
        1,
        3,
        5,
    )