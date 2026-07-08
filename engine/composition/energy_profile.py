"""
engine/composition/energy_profile.py

Defines phrase-level energy profiles used by
the Composition Engine.
"""

from dataclasses import dataclass

from engine.phrase_intent import PhraseIntent


@dataclass(slots=True, frozen=True)
class EnergyLevel:
    """
    Represents the desired musical energy for
    one phrase section.

    Value ranges from 0 to 100.
    """

    value: int

    description: str


class EnergyProfile:
    """
    Default energy profile used by the
    MusicalDirector.

    Future style packs may provide their own
    profiles (Atlanta, Drill, Melodic Trap,
    etc.).
    """

    _PROFILE = {

        PhraseIntent.INTRODUCE: EnergyLevel(

            value=40,

            description="Introduce the musical idea."

        ),

        PhraseIntent.DEVELOP: EnergyLevel(

            value=75,

            description="Increase momentum."

        ),

        PhraseIntent.CONTRAST: EnergyLevel(

            value=90,

            description="Highest phrase intensity."

        ),

        PhraseIntent.RESOLVE: EnergyLevel(

            value=45,

            description="Release tension and resolve."

        ),

    }

    @classmethod
    def energy_for(
        cls,
        intent: PhraseIntent,
    ) -> EnergyLevel:
        """
        Return the energy level associated with
        a phrase intent.
        """

        return cls._PROFILE[intent]