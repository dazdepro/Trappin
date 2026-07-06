"""
engine/performance/groove_library.py

Provides access to the collection of groove
templates used by the performance engine.
"""

from engine.performance.groove_template import (
    GrooveTemplate,
)


class GrooveLibrary:
    """
    Registry of available groove templates.
    """

    _GROOVES = {

        "Straight": GrooveTemplate(

            name="Straight",

            offsets={

                0.0: 0,
                0.5: 0,
                1.0: 0,
                1.5: 0,
                2.0: 0,
                2.5: 0,
                3.0: 0,
                3.5: 0,

            }

        ),

        "Atlanta": GrooveTemplate(

            name="Atlanta",

            offsets={

                0.0: 0,
                0.5: 10,
                1.0: 0,
                1.5: -6,
                2.0: 0,
                2.5: 8,
                3.0: 0,
                3.5: -4,

            }

        ),

        "Dark Trap": GrooveTemplate(

            name="Dark Trap",

            offsets={

                0.0: 0,
                0.5: 6,
                1.0: 0,
                1.5: -4,
                2.0: 0,
                2.5: 6,
                3.0: 0,
                3.5: -3,

            }

        ),

        "Drill": GrooveTemplate(

            name="Drill",

            offsets={

                0.0: 0,
                0.5: 14,
                1.0: 0,
                1.5: -10,
                2.0: 0,
                2.5: 12,
                3.0: 0,
                3.5: -8,

            }

        ),

        "Boom Bap": GrooveTemplate(

            name="Boom Bap",

            offsets={

                0.0: 0,
                0.5: 4,
                1.0: 0,
                1.5: -2,
                2.0: 0,
                2.5: 4,
                3.0: 0,
                3.5: -2,

            }

        ),

    }

    @classmethod
    def get(
        cls,
        name: str
    ) -> GrooveTemplate:
        """
        Return the requested groove template.

        Raises
        ------
        ValueError
            If the groove does not exist.
        """

        try:

            return cls._GROOVES[name]

        except KeyError as exc:

            available = ", ".join(
                cls.available()
            )

            raise ValueError(

                f"Unknown groove '{name}'. "
                f"Available grooves: {available}"

            ) from exc

    @classmethod
    def available(
        cls
    ) -> list[str]:
        """
        Return the available groove names.
        """

        return sorted(
            cls._GROOVES.keys()
        )