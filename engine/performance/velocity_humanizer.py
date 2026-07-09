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
    Applies musical velocity variation while
    shaping dynamics across the phrase.
    """

    MIN_VELOCITY = 1

    MAX_VELOCITY = 127

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply expressive velocity variations.
        """

        profile = PerformanceManager.profile()

        humanized = []

        total_events = len(events)

        for index, event in enumerate(events):

            if total_events > 1:

                progress = index / (
                    total_events - 1
                )

            else:

                progress = 0.0

            #
            # Dynamic curve
            #

            if progress < 0.25:

                phrase_boost = -2

            elif progress < 0.75:

                phrase_boost = 3

            else:

                phrase_boost = 1

            variation = random.randint(

                -profile.velocity_variation,

                profile.velocity_variation,

            )

            velocity = event.velocity

            velocity += phrase_boost

            velocity += variation

            velocity = max(

                cls.MIN_VELOCITY,

                min(

                    cls.MAX_VELOCITY,

                    velocity,

                ),

            )

            humanized.append(

                event.copy(
                    velocity=velocity
                )

            )

        return humanized