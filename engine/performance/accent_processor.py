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
    Applies expressive accents based on the
    musical position of each note.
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

        total_events = len(events)

        for index, event in enumerate(events):

            velocity = event.velocity

            #
            # Phrase shaping
            #

            if total_events > 1:

                progress = index / (total_events - 1)

            else:

                progress = 0.0

            #
            # Intro
            #

            if progress < 0.25:

                velocity += 2

            #
            # Build
            #

            elif progress < 0.75:

                velocity += 5

            #
            # Resolve
            #

            else:

                velocity += 3

            #
            # Structural accents
            #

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