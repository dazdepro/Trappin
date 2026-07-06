"""
engine/performance/humanizer.py

Applies subtle human-like timing variations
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


class Humanizer(PerformanceProcessor):
    """
    Applies subtle timing variations while
    preserving the musical structure.
    """

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply small timing deviations.
        """

        profile = PerformanceManager.profile()

        humanized = []

        previous_start = 0

        for event in events:

            shift = random.randint(
                -profile.timing_humanize,
                profile.timing_humanize
            )

            start = max(
                0,
                event.start_tick + shift
            )

            if start < previous_start:
                start = previous_start

            humanized.append(
                event.copy(
                    start_tick=start
                )
            )

            previous_start = start

        return humanized