"""
engine/midi_utils.py

Shared MIDI utility functions used by the
rendering and writing stages.
"""


class MidiUtils:
    """
    Utility functions for MIDI conversion.

    This module contains shared functionality
    that is independent of rendering or file
    writing.
    """

    TICKS_PER_BEAT = 480

    BEATS_PER_BAR = 4

    NOTE_TO_SEMITONE = {

        "C": 0,

        "C#": 1,

        "D": 2,

        "D#": 3,

        "E": 4,

        "F": 5,

        "F#": 6,

        "G": 7,

        "G#": 8,

        "A": 9,

        "A#": 10,

        "B": 11,

    }

    @classmethod
    def note_to_midi(
        cls,
        note: str,
        octave: int
    ) -> int:
        """
        Convert a note name and octave to a
        MIDI note number.
        """

        semitone = cls.NOTE_TO_SEMITONE[
            note
        ]

        return (
            (octave + 1) * 12
            + semitone
        )

    @classmethod
    def beat_to_ticks(
        cls,
        beat: float
    ) -> int:
        """
        Convert beats into MIDI ticks.
        """

        return round(
            beat * cls.TICKS_PER_BEAT
        )