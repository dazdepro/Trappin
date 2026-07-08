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
    Represents the desired musical direction
    for a phrase bar.

    The MusicalDirector does not generate
    melodies. It only decides what musical
    characteristics the existing engines
    should aim for.
    """

    energy: str

    variation: str

    tension: str


class MusicalDirector:
    """
    Coordinates musical intent before the
    Composition Engine performs any work.
    """

    @staticmethod
    def decide(
        intent: PhraseIntent
    ) -> MusicalDecision:
        """
        Return the desired musical direction
        for the supplied phrase intent.
        """

        if intent == PhraseIntent.INTRODUCE:

            return MusicalDecision(

                energy="medium",

                variation="repeat",

                tension="stable",

            )

        if intent == PhraseIntent.DEVELOP:

            return MusicalDecision(

                energy="high",

                variation="neighbor",

                tension="build",

            )

        if intent == PhraseIntent.CONTRAST:

            return MusicalDecision(

                energy="low",

                variation="passing",

                tension="release",

            )

        return MusicalDecision(

            energy="medium",

            variation="resolve",

            tension="resolve",

        )