"""
engine/midi_event.py

Represents a rendered MIDI note before it is
written to a MIDI file.
"""

from dataclasses import dataclass
from dataclasses import replace


@dataclass(slots=True)
class MidiEvent:
    """
    A single rendered MIDI note.

    Unlike Melody objects, MidiEvents contain
    only the information required by the
    performance engine and MIDI writer.
    """

    # MIDI data
    note: int

    velocity: int

    start_tick: int

    duration: int

    # Musical context
    bar: int

    beat: float

    is_bar_start: bool

    def copy(
        self,
        **changes
    ) -> "MidiEvent":
        """
        Return a copy of this event with one or
        more fields replaced.
        """

        return replace(
            self,
            **changes
        )