"""
engine/performance/velocity_humanizer.py

Applies subtle human-like velocity variations
to rendered MIDI events.
"""

import random

from engine.midi_event import MidiEvent
from engine.performance.performance_manager import (
    PerformanceManager,
)
from engine.performance.performance_processor import (
    PerformanceProcessor,
)


class VelocityHumanizer(PerformanceProcessor):
    """
    Applies small velocity variations while
    preserving the musical character.
    """

    MIN_VELOCITY = 1

    MAX_VELOCITY = 127

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply subtle velocity variations.
        """

        profile = PerformanceManager.profile()

        humanized = []

        for event in events:

            variation = random.randint(
                -profile.velocity_variation,
                profile.velocity_variation
            )

            velocity = max(

                cls.MIN_VELOCITY,

                min(

                    cls.MAX_VELOCITY,

                    event.velocity + variation

                )

            )

            humanized.append(

                event.copy(
                    velocity=velocity
                )

            )

        return humanized