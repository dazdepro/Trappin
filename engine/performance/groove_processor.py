"""
engine/performance/groove_processor.py

Applies groove templates to rendered MIDI
events.
"""

from engine.midi_event import MidiEvent
from engine.performance.groove_library import (
    GrooveLibrary,
)
from engine.performance.performance_manager import (
    PerformanceManager,
)
from engine.performance.performance_processor import (
    PerformanceProcessor,
)


class GrooveProcessor(PerformanceProcessor):
    """
    Applies groove timing offsets while
    shaping groove across the phrase.
    """

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply groove timing.
        """

        profile = PerformanceManager.profile()

        template = GrooveLibrary.get(
            profile.groove
        )

        grooved = []

        total_events = len(events)

        for index, event in enumerate(events):

            if total_events > 1:

                progress = index / (
                    total_events - 1
                )

            else:

                progress = 0.0

            #
            # Groove grows through the phrase
            #

            if progress < 0.25:

                strength = (
                    profile.groove_strength
                    * 0.80
                )

            elif progress < 0.75:

                strength = (
                    profile.groove_strength
                )

            else:

                strength = (
                    profile.groove_strength
                    * 1.15
                )

            offset = int(

                template.offset_for(
                    event.beat
                )

                * strength

            )

            start = max(
                0,
                event.start_tick + offset
            )

            grooved.append(

                event.copy(
                    start_tick=start
                )

            )

        return grooved