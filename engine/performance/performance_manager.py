"""
engine/performance/performance_manager.py

Central manager for performance profiles.
"""

from engine.performance.groove_processor import (
    GrooveProcessor,
)
from engine.performance.performance_profile import (
    PerformanceProfile,
)
from engine.performance.performance_profile_library import (
    PerformanceProfileLibrary,
)


class PerformanceManager:
    """
    Manages the active performance profile for
    the Performance Engine.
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

        profile = PerformanceProfileLibrary.get(
            name
        )

        cls._profile = profile

        GrooveProcessor.set_groove(
            profile.groove
        )

    @classmethod
    def profile(
        cls
    ) -> PerformanceProfile:
        """
        Return the active performance profile.
        """

        return cls._profile