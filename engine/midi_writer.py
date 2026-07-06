"""
engine/midi_writer.py

Exports generated phrases to MIDI using the
performance rendering pipeline.
"""

from pathlib import Path

from mido import Message
from mido import MetaMessage
from mido import MidiFile
from mido import MidiTrack
from mido import bpm2tempo

from engine.midi_event import MidiEvent
from engine.performance.performance_pipeline import PerformancePipeline


class MidiWriter:
    """
    Converts generated phrases into a standard
    MIDI file.

    Notes are first rendered into MidiEvent
    objects, then passed through the performance
    pipeline before being written to disk.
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
        Convert a note name and octave into
        a MIDI note number.
        """

        semitone = cls.NOTE_TO_SEMITONE[note]

        return (octave + 1) * 12 + semitone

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

    @classmethod
    def render_events(
        cls,
        phrase
    ) -> list[MidiEvent]:
        """
        Render a phrase into MidiEvents.
        """

        events: list[MidiEvent] = []

        for bar_index, bar in enumerate(phrase.bars):

            melody = bar.melody

            notes = melody.notes

            beats = melody.rhythm

            velocities = melody.velocities

            octave = melody.octave

            bar_start = (
                bar_index *
                cls.BEATS_PER_BAR
            )

            for index, note in enumerate(notes):

                beat = beats[index]

                absolute_start = (
                    bar_start +
                    beat
                )

                start_tick = cls.beat_to_ticks(
                    absolute_start
                )

                if index < len(beats) - 1:

                    absolute_end = (
                        bar_start +
                        beats[index + 1]
                    )

                else:

                    absolute_end = (
                        bar_start +
                        cls.BEATS_PER_BAR
                    )

                end_tick = cls.beat_to_ticks(
                    absolute_end
                )

                duration = max(
                    1,
                    end_tick - start_tick
                )

                events.append(

                    MidiEvent(

                        note=cls.note_to_midi(
                            note,
                            octave
                        ),

                        velocity=velocities[index],

                        start_tick=start_tick,

                        duration=duration,

                        bar=bar_index,

                        beat=beat,

                        is_bar_start=(index == 0)

                    )

                )

        return events

    @classmethod
    def write_phrase(
        cls,
        phrase,
        tempo: int,
        output_file: str = "output/trappin_phrase.mid"
    ) -> Path:
        """
        Export a generated phrase as a MIDI file.
        """

        midi = MidiFile(
            ticks_per_beat=cls.TICKS_PER_BEAT
        )

        track = MidiTrack()

        midi.tracks.append(track)

        track.append(

            MetaMessage(

                "set_tempo",

                tempo=bpm2tempo(
                    tempo
                ),

                time=0

            )

        )

        events = cls.render_events(
            phrase
        )

        events = PerformancePipeline.process(
            events
        )

        events.sort(
            key=lambda event: event.start_tick
        )

        current_tick = 0

        for event in events:

            delta = max(
                0,
                event.start_tick -
                current_tick
            )

            track.append(

                Message(

                    "note_on",

                    note=event.note,

                    velocity=event.velocity,

                    time=delta

                )

            )

            track.append(

                Message(

                    "note_off",

                    note=event.note,

                    velocity=64,

                    time=event.duration

                )

            )

            current_tick = (
                event.start_tick +
                event.duration
            )

        output_path = Path(
            output_file
        )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        midi.save(
            output_path
        )

        return output_path
