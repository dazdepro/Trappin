"""
engine/performance/groove_processor.py

Applies groove templates to rendered MIDI
events.
"""

from engine.midi_event import MidiEvent
from engine.performance.groove_library import (
    GrooveLibrary,
)
from engine.performance.performance_processor import (
    PerformanceProcessor,
)


class GrooveProcessor(PerformanceProcessor):
    """
    Applies a groove template to MIDI events.

    Groove templates shift note timing to give
    the performance a stylistic rhythmic feel.
    """

    _groove_name = "Straight"

    @classmethod
    def set_groove(
        cls,
        groove: str
    ) -> None:
        """
        Select the groove template that will be
        applied during performance rendering.
        """

        GrooveLibrary.get(groove)

        cls._groove_name = groove

    @classmethod
    def current_groove(
        cls
    ) -> str:
        """
        Return the currently selected groove.
        """

        return cls._groove_name

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply groove timing offsets to all MIDI
        events.
        """

        template = GrooveLibrary.get(
            cls._groove_name
        )

        grooved = []

        for event in events:

            offset = template.offset_for(
                event.beat
            )

            start_tick = max(
                0,
                event.start_tick + offset
            )

            grooved.append(

                event.copy(
                    start_tick=start_tick
                )

            )

        return grooved