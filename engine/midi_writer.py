"""
engine/midi_writer.py

Exports generated phrases to MIDI.
"""

from pathlib import Path

from mido import Message
from mido import MidiFile
from mido import MidiTrack
from mido import MetaMessage
from mido import bpm2tempo


class MidiWriter:
    """
    Converts a generated phrase into
    a standard MIDI file.
    """

    TICKS_PER_BEAT = 480

    # Temporary register for Version 1.
    # A future RegisterEngine will replace this.
    DEFAULT_OCTAVE = 4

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
        "B": 11

    }

    @classmethod
    def note_to_midi(
        cls,
        note: str,
        octave: int = DEFAULT_OCTAVE
    ) -> int:
        """
        Convert a note name into
        a MIDI note number.
        """

        semitone = cls.NOTE_TO_SEMITONE[note]

        return (octave + 1) * 12 + semitone

    @classmethod
    def write_phrase(
        cls,
        phrase,
        tempo: int,
        output_file: str = "output/trappin_phrase.mid"
    ) -> Path:
        """
        Export a Phrase to a MIDI file.
        """

        midi = MidiFile()

        track = MidiTrack()

        midi.tracks.append(track)

        track.append(

            MetaMessage(

                "set_tempo",

                tempo=bpm2tempo(tempo),

                time=0

            )

        )

        for bar in phrase.bars:

            for note in bar.melody.notes:

                midi_note = cls.note_to_midi(note)

                track.append(

                    Message(

                        "note_on",

                        note=midi_note,

                        velocity=100,

                        time=0

                    )

                )

                track.append(

                    Message(

                        "note_off",

                        note=midi_note,

                        velocity=64,

                        time=cls.TICKS_PER_BEAT

                    )

                )

        output_path = Path(output_file)

        output_path.parent.mkdir(

            parents=True,

            exist_ok=True

        )

        midi.save(output_path)

        return output_path