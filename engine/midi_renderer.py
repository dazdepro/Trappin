"""
engine/midi_renderer.py

Converts composed phrases into rendered MIDI
events.

The renderer translates musical objects into
performance-ready MidiEvents. It performs no
humanization and writes no MIDI files.
"""

from engine.midi_event import MidiEvent
from engine.midi_utils import MidiUtils


class MidiRenderer:
    """
    Renders phrases into MIDI events.
    """

    @classmethod
    def render_phrase(
        cls,
        phrase,
    ) -> list[MidiEvent]:
        """
        Render a Phrase into a sequence of
        MidiEvents.
        """

        events: list[MidiEvent] = []

        for bar_index, bar in enumerate(
            phrase.bars
        ):

            melody = bar.melody

            bar_start = (
                bar_index
                * MidiUtils.BEATS_PER_BAR
            )

            notes = melody.notes

            beats = melody.rhythm

            velocities = melody.velocities

            octave = melody.octave

            for index, note in enumerate(
                notes
            ):

                absolute_start = (
                    bar_start
                    + beats[index]
                )

                start_tick = (
                    MidiUtils.beat_to_ticks(
                        absolute_start
                    )
                )

                if index < len(beats) - 1:

                    absolute_end = (
                        bar_start
                        + beats[index + 1]
                    )

                else:

                    absolute_end = (
                        bar_start
                        + MidiUtils.BEATS_PER_BAR
                    )

                end_tick = (
                    MidiUtils.beat_to_ticks(
                        absolute_end
                    )
                )

                events.append(

                    MidiEvent(

                        note=MidiUtils.note_to_midi(
                            note,
                            octave
                        ),

                        velocity=velocities[index],

                        start_tick=start_tick,

                        duration=(
                            end_tick
                            - start_tick
                        ),

                        bar=bar_index,

                        beat=beats[index],

                        is_bar_start=(
                            index == 0
                        ),

                    )

                )

        return events