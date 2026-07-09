from engine.composition.musical_director import (
    MusicalDirector,
)
from engine.phrase_intent import PhraseIntent


def test_atlanta_develop():

    decision = MusicalDirector.decide(
        PhraseIntent.DEVELOP,
        "Atlanta",
    )

    assert decision.energy == "high"
    assert decision.variation == "passing"
    assert decision.tension == "build"


def test_default_resolve():

    decision = MusicalDirector.decide(
        PhraseIntent.RESOLVE,
    )

    assert decision.energy == "medium"
    assert decision.variation == "resolve"
    assert decision.tension == "resolve"