"""
engine/performance/performance_processor.py

Base class for all performance processors.
"""

from abc import ABC
from abc import abstractmethod

from engine.midi_event import MidiEvent


class PerformanceProcessor(ABC):
    """
    Base class for all performance processors.

    Every processor receives a list of MidiEvents,
    performs one musical transformation, and
    returns a new list of MidiEvents.
    """

    @classmethod
    @abstractmethod
    def apply(
        cls,
        events: list[MidiEvent]
    ) -> list[MidiEvent]:
        """
        Process MIDI events.
        """
        raise NotImplementedError