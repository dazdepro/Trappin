"""
engine/performance/velocity_humanizer.py

Applies subtle human-like velocity variations
to rendered MIDI events.
"""

import random

from engine.midi_event import MidiEvent
from engine.performance.performance_processor import (
    PerformanceProcessor,
)


class VelocityHumanizer(PerformanceProcessor):
    """
    Applies subtle velocity variations while
    preserving the musical character.
    """

    MAX_VARIATION = 5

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

        humanized = []

        for event in events:

            variation = random.randint(
                -cls.MAX_VARIATION,
                cls.MAX_VARIATION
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