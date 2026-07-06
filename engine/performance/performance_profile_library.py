"""
engine/performance/performance_profile_library.py

Registry of built-in performance profiles.
"""

from engine.performance.performance_profile import (
    PerformanceProfile,
)


class PerformanceProfileLibrary:
    """
    Registry of built-in performance profiles.
    """

    _PROFILES = {

        "Straight": PerformanceProfile(

            name="Straight",

            groove="Straight",

            groove_strength=1.0,

            timing_humanize=2,

            swing=0.0,

            velocity_variation=3,

            bar_start_accent=6,

            downbeat_accent=3,

        ),

        "Atlanta": PerformanceProfile(

            name="Atlanta",

            groove="Atlanta",

            groove_strength=1.0,

            timing_humanize=4,

            swing=0.0,

            velocity_variation=5,

            bar_start_accent=8,

            downbeat_accent=4,

        ),

        "Dark Trap": PerformanceProfile(

            name="Dark Trap",

            groove="Dark Trap",

            groove_strength=0.9,

            timing_humanize=5,

            swing=0.0,

            velocity_variation=6,

            bar_start_accent=8,

            downbeat_accent=5,

        ),

        "Drill": PerformanceProfile(

            name="Drill",

            groove="Drill",

            groove_strength=1.1,

            timing_humanize=6,

            swing=0.0,

            velocity_variation=7,

            bar_start_accent=10,

            downbeat_accent=5,

        ),

        "Boom Bap": PerformanceProfile(

            name="Boom Bap",

            groove="Boom Bap",

            groove_strength=0.8,

            timing_humanize=3,

            swing=0.15,

            velocity_variation=4,

            bar_start_accent=7,

            downbeat_accent=4,

        ),

    }

    @classmethod
    def get(
        cls,
        name: str
    ) -> PerformanceProfile:
        """
        Return the requested performance profile.
        """

        try:

            return cls._PROFILES[name]

        except KeyError as exc:

            available = ", ".join(
                cls.available()
            )

            raise ValueError(

                f"Unknown performance profile "
                f"'{name}'. Available profiles: "
                f"{available}"

            ) from exc

    @classmethod
    def available(
        cls
    ) -> list[str]:
        """
        Return the names of all registered
        performance profiles.
        """

        return sorted(
            cls._PROFILES.keys()
        )