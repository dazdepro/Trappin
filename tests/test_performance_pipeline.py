from engine.midi_event import MidiEvent
from engine.performance.performance_pipeline import (
    PerformancePipeline,
)


def make_events():

    return [

        MidiEvent(

            note=60,

            velocity=90,

            start_tick=0,

            duration=480,

            bar=1,

            beat=0.0,

            is_bar_start=True,

        ),

        MidiEvent(

            note=64,

            velocity=90,

            start_tick=480,

            duration=480,

            bar=1,

            beat=1.0,

            is_bar_start=False,

        ),

        MidiEvent(

            note=67,

            velocity=90,

            start_tick=960,

            duration=480,

            bar=1,

            beat=2.0,

            is_bar_start=False,

        ),

    ]


def test_pipeline_preserves_event_count():

    events = make_events()

    processed = PerformancePipeline.process(
        events
    )

    assert len(processed) == len(events)


def test_pipeline_returns_midi_events():

    processed = PerformancePipeline.process(
        make_events()
    )

    assert all(

        isinstance(
            event,
            MidiEvent,
        )

        for event in processed

    )


def test_pipeline_preserves_note_numbers():

    events = make_events()

    processed = PerformancePipeline.process(
        events
    )

    assert [

        event.note

        for event in processed

    ] == [

        event.note

        for event in events

    ]