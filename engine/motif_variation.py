"""
engine/motif_variation.py

Creates controlled variations of melodic motifs.

The Variation Engine transforms an existing
motif into a new motif while preserving its
recognisable musical identity.
"""

from engine.motif import Motif


class MotifVariation:
    """
    Creates deterministic motif variations.
    """

    @staticmethod
    def repeat(
        motif: Motif
    ) -> Motif:
        """
        Return an identical copy of the motif.
        """

        return Motif(

            name=f"{motif.name} Repeat",

            degrees=motif.degrees.copy(),

            rhythm=motif.rhythm.copy(),

        )

    @staticmethod
    def ending_variation(
        motif: Motif,
        ending_degree: int
    ) -> Motif:
        """
        Change only the final degree while
        preserving the rest of the motif.
        """

        if motif.length() == 0:

            return motif

        degrees = motif.degrees.copy()

        degrees[-1] = ending_degree

        return Motif(

            name=f"{motif.name} Ending",

            degrees=degrees,

            rhythm=motif.rhythm.copy(),

        )

    @staticmethod
    def rhythm_variation(
        motif: Motif,
        rhythm: list[float]
    ) -> Motif:
        """
        Replace the rhythm while preserving
        the melodic contour.
        """

        if len(rhythm) != motif.length():

            raise ValueError(

                "Rhythm variation must contain "
                "the same number of beats as "
                "the motif."

            )

        return Motif(

            name=f"{motif.name} Rhythm",

            degrees=motif.degrees.copy(),

            rhythm=rhythm.copy(),

        )