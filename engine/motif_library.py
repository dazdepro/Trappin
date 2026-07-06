"""
engine/motif_library.py

Registry of reusable motifs used by the
Composition Engine.
"""

from engine.motif import Motif


class MotifLibrary:
    """
    Registry of built-in motifs.
    """

    _MOTIFS = {

        "Bounce A": Motif(

            name="Bounce A",

            degrees=[1, 3, 5, 3],

            rhythm=[0.0, 1.5, 2.0, 3.0],

        ),

        "Bounce B": Motif(

            name="Bounce B",

            degrees=[1, 4, 5, 3],

            rhythm=[0.0, 1.5, 2.0, 3.0],

        ),

        "Trap Walk": Motif(

            name="Trap Walk",

            degrees=[5, 4, 3, 2],

            rhythm=[0.0, 1.0, 2.0, 3.0],

        ),

        "Dark Flow": Motif(

            name="Dark Flow",

            degrees=[6, 5, 3, 2],

            rhythm=[0.0, 1.0, 2.0, 3.0],

        ),

    }

    @classmethod
    def get(
        cls,
        name: str
    ) -> Motif:
        """
        Return a motif by name.
        """

        try:

            return cls._MOTIFS[name]

        except KeyError as exc:

            available = ", ".join(
                cls.available()
            )

            raise ValueError(

                f"Unknown motif '{name}'. "
                f"Available motifs: {available}"

            ) from exc

    @classmethod
    def available(
        cls
    ) -> list[str]:
        """
        Return the names of all registered
        motifs.
        """

        return sorted(
            cls._MOTIFS.keys()
        )

    @classmethod
    def register(
        cls,
        motif: Motif
    ) -> None:
        """
        Register a new motif.
        """

        motif.validate()

        cls._MOTIFS[motif.name] = motif

    @classmethod
    def exists(
        cls,
        name: str
    ) -> bool:
        """
        Return True if the motif exists.
        """

        return name in cls._MOTIFS