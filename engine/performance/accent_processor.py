"""
engine/performance/accent_processor.py

Adds musical accents to important notes.
"""

from engine.midi_event import MidiEvent
from engine.performance.performance_manager import (
    PerformanceManager,
)
from engine.performance.performance_processor import (
    PerformanceProcessor,
)


class AccentProcessor(PerformanceProcessor):
    """
    Applies expressive accents to structurally
    important notes.
    """

    MAX_VELOCITY = 127

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply musical accents.
        """

        profile = PerformanceManager.profile()

        accented = []

        for event in events:

            velocity = event.velocity

            if event.is_bar_start:

                velocity += profile.bar_start_accent

            elif event.beat == 0:

                velocity += profile.downbeat_accent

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