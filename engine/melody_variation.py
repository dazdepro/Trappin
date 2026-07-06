"""
engine/melody_variation.py

Creates controlled variations of Melody
objects while preserving their musical
identity.
"""

from engine.melody_models import Melody


class MelodyVariation:
    """
    Creates deterministic Melody variations.

    Every variation returns a new Melody
    instance and never mutates the original.
    """

    @staticmethod
    def repeat(
        melody: Melody
    ) -> Melody:
        """
        Return an identical copy of the melody.
        """

        return Melody(

            pattern_name=f"{melody.pattern_name} Repeat",

            notes=melody.notes.copy(),

            degrees=melody.degrees.copy(),

            rhythm_name=melody.rhythm_name,

            rhythm=melody.rhythm.copy(),

            octave=melody.octave,

            velocities=melody.velocities.copy(),

        )

    @staticmethod
    def ending_variation(
        melody: Melody,
        ending_degree: int,
        ending_note: str
    ) -> Melody:
        """
        Change only the final note and degree
        while preserving the rest of the melody.
        """

        if not melody.notes:

            return MelodyVariation.repeat(
                melody
            )

        notes = melody.notes.copy()

        degrees = melody.degrees.copy()

        notes[-1] = ending_note

        degrees[-1] = ending_degree

        return Melody(

            pattern_name=(
                f"{melody.pattern_name} Ending"
            ),

            notes=notes,

            degrees=degrees,

            rhythm_name=melody.rhythm_name,

            rhythm=melody.rhythm.copy(),

            octave=melody.octave,

            velocities=melody.velocities.copy(),

        )

    @staticmethod
    def rhythm_variation(
        melody: Melody,
        rhythm: list[float]
    ) -> Melody:
        """
        Replace the rhythm while preserving the
        melodic contour.
        """

        if len(rhythm) != len(
            melody.notes
        ):

            raise ValueError(

                "Rhythm variation must contain "
                "the same number of beats as "
                "the melody."

            )

        return Melody(

            pattern_name=(
                f"{melody.pattern_name} Rhythm"
            ),

            notes=melody.notes.copy(),

            degrees=melody.degrees.copy(),

            rhythm_name=(
                f"{melody.rhythm_name} Variation"
            ),

            rhythm=rhythm.copy(),

            octave=melody.octave,

            velocities=melody.velocities.copy(),

        )