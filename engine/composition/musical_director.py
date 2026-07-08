"""
engine/composition/musical_director.py

Coordinates high-level musical decisions for
the Composition Engine.
"""

from dataclasses import dataclass

from engine.composition.energy_profile import (
    EnergyProfile,
)
from engine.phrase_intent import PhraseIntent


@dataclass(slots=True, frozen=True)
class MusicalDecision:
    """
    Represents the desired musical direction
    for a phrase bar.
    """

    energy: int

    energy_description: str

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

        energy = EnergyProfile.energy_for(
            intent
        )

        if intent == PhraseIntent.INTRODUCE:

            return MusicalDecision(

                energy=energy.value,

                energy_description=energy.description,

                variation="repeat",

                tension="stable",

            )

        if intent == PhraseIntent.DEVELOP:

            return MusicalDecision(

                energy=energy.value,

                energy_description=energy.description,

                variation="neighbor",

                tension="build",

            )

        if intent == PhraseIntent.CONTRAST:

            return MusicalDecision(

                energy=energy.value,

                energy_description=energy.description,

                variation="passing",

                tension="release",

            )

        return MusicalDecision(

            energy=energy.value,

            energy_description=energy.description,

            variation="resolve",

            tension="resolve",

        )