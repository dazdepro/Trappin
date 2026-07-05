"""
engine/register_engine.py

Determines the melodic register used during
composition.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class RegisterProfile:
    """
    Describes the preferred melodic register.
    """

    octave: int


class RegisterEngine:
    """
    Chooses the melodic register for a style.
    """

    _STYLE_REGISTERS = {

        "Atlanta": RegisterProfile(octave=4),

        # Future styles:
        # "Drill": RegisterProfile(octave=4),
        # "Boom Bap": RegisterProfile(octave=4),
    }

    @classmethod
    def choose(
        cls,
        style_name: str
    ) -> RegisterProfile:
        """
        Return the preferred register for a style.
        """

        return cls._STYLE_REGISTERS.get(
            style_name,
            RegisterProfile(octave=4)
        )