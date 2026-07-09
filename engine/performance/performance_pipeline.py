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
    in a deterministic order.
    """

    PROCESSORS = (

        Humanizer,

        GrooveProcessor,

        AccentProcessor,

        VelocityHumanizer,

    )

    @classmethod
    def process(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Run every registered processor.

        Each processor returns a new list of
        MIDI events, allowing the pipeline to
        remain stateless and easy to extend.
        """

        processed = events

        for processor in cls.PROCESSORS:

            processed = processor.apply(
                processed
            )

        return processed