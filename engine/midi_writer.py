"""
engine/midi_writer.py

Exports generated phrases to MIDI.
"""

from pathlib import Path

from mido import Message
from mido import MetaMessage
from mido import MidiFile
from mido import MidiTrack
from mido import bpm2tempo


class MidiWriter:
    """
    Converts a generated phrase into
    a standard MIDI file.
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
        Convert a note name into a MIDI note number.
        """

        semitone = cls.NOTE_TO_SEMITONE[note]

        return (octave + 1) * 12 + semitone

    @classmethod
    def beat_to_ticks(
        cls,
        beat: float
    ) -> int:
        """
        Convert beat positions into MIDI ticks.
        """

        return round(beat * cls.TICKS_PER_BEAT)

    @classmethod
    def write_phrase(
        cls,
        phrase,
        tempo: int,
        output_file: str = "output/trappin_phrase.mid"
    ) -> Path:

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

        current_tick = 0

        for bar_index, bar in enumerate(phrase.bars):

            notes = bar.melody.notes

            beats = bar.melody.rhythm

            octave = bar.melody.octave

            bar_start = bar_index * cls.BEATS_PER_BAR

            for index, note in enumerate(notes):

                absolute_start = bar_start + beats[index]

                start_tick = cls.beat_to_ticks(
                    absolute_start
                )

                if index < len(beats) - 1:

                    absolute_end = (
                        bar_start
                        + beats[index + 1]
                    )

                else:

                    absolute_end = (
                        bar_start
                        + cls.BEATS_PER_BAR
                    )

                end_tick = cls.beat_to_ticks(
                    absolute_end
                )

                midi_note = cls.note_to_midi(
                    note,
                    octave
                )

                delta = start_tick - current_tick

                track.append(

                    Message(

                        "note_on",

                        note=midi_note,

                        velocity=100,

                        time=delta

                    )

                )

                duration = end_tick - start_tick

                track.append(

                    Message(

                        "note_off",

                        note=midi_note,

                        velocity=64,

                        time=duration

                    )

                )

                current_tick = end_tick

        output_path = Path(output_file)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        midi.save(output_path)

        return output_path