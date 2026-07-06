"""
engine/performance/performance_manager.py

Central manager for performance profiles.
"""

from engine.performance.performance_profile import (
    PerformanceProfile,
)
from engine.performance.performance_profile_library import (
    PerformanceProfileLibrary,
)


class PerformanceManager:
    """
    Manages the active performance profile.
    """

    _profile = PerformanceProfileLibrary.get(
        "Straight"
    )

    @classmethod
    def set_profile(
        cls,
        name: str
    ) -> None:
        """
        Activate a performance profile.
        """

        cls._profile = (
            PerformanceProfileLibrary.get(
                name
            )
        )

    @classmethod
    def profile(
        cls
    ) -> PerformanceProfile:
        """
        Return the active performance profile.
        """

        return cls._profile