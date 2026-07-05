# TRAPPIN Changelog

All notable changes to the TRAPPIN project are documented in this file.

The project follows capability-based versioning, where each release introduces a complete musical capability.

---

# v1.0.0-alpha.4

## Added

- VelocityEngine
- Per-note expressive velocity generation
- Velocity-aware MIDI rendering

## Changed

- Melody now stores velocity profiles
- MidiWriter now renders note-specific velocities
- VariationEngine preserves expressive metadata

## Fixed

- Resolved missing velocity metadata during melody variation
- Fixed MIDI export issues caused by incomplete Melody reconstruction

---

# v1.0.0-alpha.3

## Added

- RegisterEngine
- Style-based register selection

## Changed

- Melody now stores octave information
- MidiWriter renders melodies using generated register

---

# v1.0.0-alpha.2

## Added

- RhythmSelector
- Rhythm pattern loading
- Rhythm-aware MIDI timing

## Changed

- Melody now stores rhythm information
- MIDI timing derived from rhythm patterns instead of fixed durations

---

# v1.0.0-alpha.1

## Added

- PhraseBuilder
- Composer
- MelodyGenerator
- VariationEngine
- MIDI export
- Phrase structures
- Musical intent
- Style Pack loading

---

# Upcoming

## Milestone 2

Planned:

- Humanizer
- Phrase Dynamics
- Accent modelling
- Swing
- Articulation

---

## Milestone 3

Planned:

- Chord Engine
- Bass Engine
- Countermelody
- Harmonic progression

---

## Milestone 4

Planned:

- Arrangement Engine
- Section Builder
- Producer Toolkit
- FL Studio enhancements

---

Document Version : 1.0

Applies To : TRAPPIN v1.0.0-alpha