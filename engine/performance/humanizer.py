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
    Applies musical timing variation while
    preserving phrase structure.
    """

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply timing deviations that become
        slightly more expressive as the phrase
        develops.
        """

        profile = PerformanceManager.profile()

        humanized = []

        previous_start = 0

        total_events = len(events)

        for index, event in enumerate(events):

            if total_events > 1:

                progress = index / (
                    total_events - 1
                )

            else:

                progress = 0.0

            #
            # Increase timing freedom as the
            # phrase develops.
            #

            if progress < 0.25:

                amount = int(
                    profile.timing_humanize
                    * 0.60
                )

            elif progress < 0.75:

                amount = profile.timing_humanize

            else:

                amount = int(
                    profile.timing_humanize
                    * 1.20
                )

            shift = random.randint(
                -amount,
                amount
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