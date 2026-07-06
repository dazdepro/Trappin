"""
engine/performance/accent_processor.py

Adds musical accents to important notes.
"""

from engine.midi_event import MidiEvent
from engine.performance.performance_processor import (
    PerformanceProcessor,
)


class AccentProcessor(PerformanceProcessor):
    """
    Applies expressive accents to structurally
    important notes.
    """

    BAR_START_BOOST = 8

    DOWNBEAT_BOOST = 4

    MAX_VELOCITY = 127

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply musical accents.
        """

        accented = []

        for event in events:

            velocity = event.velocity

            if event.is_bar_start:

                velocity += cls.BAR_START_BOOST

            elif event.beat == 0:

                velocity += cls.DOWNBEAT_BOOST

            velocity = min(
                cls.MAX_VELOCITY,
                velocity
            )

            accented.append(
                event.copy(
                    velocity=velocity
                )
            )

        return accented