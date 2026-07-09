"""
engine/composition/musical_director.py

Coordinates high-level musical decisions for
the Composition Engine.
"""

from dataclasses import dataclass

from engine.phrase_intent import PhraseIntent


@dataclass(slots=True, frozen=True)
class MusicalDecision:

    energy: str

    variation: str

    tension: str


class MusicalDirector:

    STYLE_PROFILE = {

        "Atlanta": {

            PhraseIntent.INTRODUCE:
                ("medium", "repeat", "stable"),

            PhraseIntent.DEVELOP:
                ("high", "passing", "build"),

            PhraseIntent.CONTRAST:
                ("low", "neighbor", "release"),

            PhraseIntent.RESOLVE:
                ("medium", "resolve", "resolve"),

        },

        "default": {

            PhraseIntent.INTRODUCE:
                ("medium", "repeat", "stable"),

            PhraseIntent.DEVELOP:
                ("high", "neighbor", "build"),

            PhraseIntent.CONTRAST:
                ("low", "passing", "release"),

            PhraseIntent.RESOLVE:
                ("medium", "resolve", "resolve"),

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

    @staticmethod
    def evaluate_phrase_score(
        variation_history: list[str],
    ) -> int:
        """
        Simple phrase quality score.

        Higher is better.
        """

        if not variation_history:
            return 100

        score = 100

        #
        # Penalise repeated techniques.
        #

        for previous, current in zip(
            variation_history,
            variation_history[1:],
        ):

            if previous == current:

                score -= 15

        return max(score, 0)