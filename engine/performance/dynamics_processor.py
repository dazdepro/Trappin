"""
engine/performance/dynamics_processor.py

Applies phrase-level dynamics to rendered
MIDI events.
"""

from engine.midi_event import MidiEvent
from engine.performance.performance_processor import (
    PerformanceProcessor,
)


class DynamicsProcessor(PerformanceProcessor):
    """
    Applies a musical dynamic level before
    humanization occurs.
    """

    MIN_VELOCITY = 1

    MAX_VELOCITY = 127

    DEFAULT_OFFSET = 0

    @classmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Apply phrase dynamics.

        This initial implementation keeps the
        behaviour unchanged. Future sprints
        will derive the offset from the
        MusicalDirector's energy profile.
        """

        adjusted = []

        for event in events:

            velocity = max(

                cls.MIN_VELOCITY,

                min(

                    cls.MAX_VELOCITY,

                    event.velocity
                    + cls.DEFAULT_OFFSET

                )

            )

            adjusted.append(

                event.copy(
                    velocity=velocity
                )

            )

        return adjusted