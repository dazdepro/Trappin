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
    Applies groove timing offsets to MIDI
    events using the active performance
    profile.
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

        for event in events:

            offset = int(

                template.offset_for(
                    event.beat
                )

                * profile.groove_strength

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