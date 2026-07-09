"""
engine/composition/musical_director.py

Coordinates high-level musical decisions for
the Composition Engine.
"""

from dataclasses import dataclass

from engine.phrase_intent import PhraseIntent


@dataclass(slots=True, frozen=True)
class MusicalDecision:
    """
    High-level musical direction for a phrase
    bar.
    """

    energy: str

    variation: str

    tension: str


class MusicalDirector:
    """
    Coordinates musical decisions.
    """

    STYLE_PROFILE = {

        "Atlanta": {

            PhraseIntent.INTRODUCE: (
                "medium",
                "repeat",
                "stable",
            ),

            PhraseIntent.DEVELOP: (
                "high",
                "passing",
                "build",
            ),

            PhraseIntent.CONTRAST: (
                "low",
                "neighbor",
                "release",
            ),

            PhraseIntent.RESOLVE: (
                "medium",
                "resolve",
                "resolve",
            ),

        },

        "default": {

            PhraseIntent.INTRODUCE: (
                "medium",
                "repeat",
                "stable",
            ),

            PhraseIntent.DEVELOP: (
                "high",
                "neighbor",
                "build",
            ),

            PhraseIntent.CONTRAST: (
                "low",
                "passing",
                "release",
            ),

            PhraseIntent.RESOLVE: (
                "medium",
                "resolve",
                "resolve",
            ),

        },

    }

    @classmethod
    def decide(
        cls,
        intent: PhraseIntent,
        style: str = "default",
    ) -> MusicalDecision:

        profile = cls.STYLE_PROFILE.get(
            style,
            cls.STYLE_PROFILE["default"],
        )

        energy, variation, tension = profile[
            intent
        ]

        return MusicalDecision(

            energy=energy,

            variation=variation,

            tension=tension,

        )