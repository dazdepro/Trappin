"""
engine/performance/performance_pipeline.py

Coordinates expressive performance processors.
"""

from engine.midi_event import MidiEvent
from engine.performance.accent_processor import (
    AccentProcessor,
)
from engine.performance.groove_processor import (
    GrooveProcessor,
)
from engine.performance.humanizer import (
    Humanizer,
)
from engine.performance.velocity_humanizer import (
    VelocityHumanizer,
)


class PerformancePipeline:
    """
    Applies performance processors
    in sequence.
    """

    PROCESSORS = [

        Humanizer,

        VelocityHumanizer,

        AccentProcessor,

        GrooveProcessor,

    ]

    @classmethod
    def process(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Run every registered processor
        in sequence.
        """

        for processor in cls.PROCESSORS:

            events = processor.apply(
                events
            )

        return events