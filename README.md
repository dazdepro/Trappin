# TRAPPIN

> **A modular music composition engine for generating expressive Trap MIDI phrases.**

TRAPPIN is an architecture-first music composition engine that generates musically coherent Trap melodies by combining phrase structure, musical intent, rhythm, variation, expressive performance, and MIDI rendering.

Unlike traditional random melody generators, TRAPPIN models how musical ideas are introduced, developed, contrasted, and resolved before converting them into rhythm-aware MIDI that can be imported directly into FL Studio and other Digital Audio Workstations (DAWs).

---

# Vision

The goal of TRAPPIN is to become an intelligent composition system that assists music producers by generating structured musical ideas rather than random note sequences.

Instead of replacing creativity, TRAPPIN acts as a musical collaborator capable of producing melodies that can be refined, expanded, and incorporated into complete productions.

The long-term vision includes intelligent arrangement, harmonic generation, expressive performance, and AI-assisted composition planning.

---

# Features

## Composition Engine

- Style-based melody generation
- Phrase structures (ABAB, ABBA, AABA, ABCA)
- Musical intent modelling
- Motif development and variation
- Rule-based melodic resolution

## Musical Expression

- Rhythm selection based on melodic energy
- Register (octave) selection
- Per-note velocity generation
- Rhythm-aware MIDI export

## Producer Workflow

- Standard MIDI file export
- Compatible with FL Studio
- Data-driven style packs
- Modular architecture for future expansion

---

# Composition Pipeline

TRAPPIN follows a layered composition process.

```text
Style Pack
      │
      ▼
Rule Engine
      │
      ▼
Phrase Builder
      │
      ▼
Composer
      │
      ▼
Melody Generator
      │
      ▼
Variation Engine
      │
      ▼
Rhythm Selection
      │
      ▼
Register Selection
      │
      ▼
Velocity Generation
      │
      ▼
MIDI Writer
      │
      ▼
FL Studio
```

Each component has a single responsibility, making the system modular, testable, and extensible.

---

# Project Structure

```text
Trappin/

├── engine/
│   ├── composition/
│   ├── music/
│   ├── melody_generator.py
│   ├── variation_engine.py
│   ├── phrase_builder.py
│   ├── rule_engine.py
│   ├── rhythm_selector.py
│   ├── register_engine.py
│   ├── velocity_engine.py
│   ├── midi_writer.py
│   └── ...
│
├── styles/
│   └── Atlanta/
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── COMPOSITION_ENGINE.md
│   ├── STYLE_PACKS.md
│   ├── MIDI_RENDERER.md
│   ├── ROADMAP.md
│   ├── DEVELOPMENT.md
│   └── CHANGELOG.md
│
├── output/
│
├── sandbox.py
│
├── requirements.txt
│
└── README.md
```

---

# Design Philosophy

TRAPPIN is built around a small number of engineering principles.

## Architecture First

The project separates musical composition from MIDI rendering.

The composition engine decides *what* to play.

The MIDI writer decides *how* to encode those musical decisions.

---

## One Responsibility Per Component

Each engine represents a musical concept.

Examples include:

- PhraseBuilder
- Composer
- MelodyGenerator
- VariationEngine
- RhythmSelector
- RegisterEngine
- VelocityEngine
- MidiWriter

Each component focuses on one responsibility and can evolve independently.

---

## Data-Driven Music

Musical behaviour is defined by style packs rather than hardcoded logic wherever possible.

Adding a new musical style should primarily involve creating new JSON data instead of modifying Python code.

---

## Extensibility

The architecture is designed to support future capabilities including:

- Chord generation
- Bassline generation
- Countermelodies
- Humanization
- Phrase dynamics
- AI-assisted composition

without major architectural changes.

---

# Current Status

**Version:** `v1.0.0-alpha`

Completed:

- Composition Engine
- Phrase Structure
- Musical Intent
- Variation Engine
- Rhythm Engine
- Register Engine
- Velocity Engine
- Rhythm-aware MIDI Export

---

# Roadmap

## Milestone 1 — Composition Engine ✅

- Phrase Structure
- Musical Intent
- Melody Generation
- Variation
- Rhythm
- Register
- Velocity
- MIDI Export

## Milestone 2 — Musical Expression

- Humanizer
- Phrase Dynamics
- Articulation
- Swing

## Milestone 3 — Arrangement

- Chords
- Basslines
- Countermelodies
- Call & Response

## Milestone 4 — Producer Tools

- Style Editor
- Preset Manager
- MIDI Browser
- FL Studio Integration

## Milestone 5 — AI Composer

- AI-assisted composition planning
- Intelligent phrase generation
- Style learning

---

# Requirements

- Python 3.14+
- mido
- python-rtmidi

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running TRAPPIN

Generate a phrase using the development sandbox.

```bash
python3 sandbox.py
```

The sandbox will:

- Generate a complete musical phrase
- Display the phrase structure
- Export a MIDI file

Example output:

```text
Style      : Atlanta
Key        : F# Minor
Tempo      : 145 BPM
Structure  : ABBA

Bar 1
Intent  : Introduce
Pattern : Bounce A
Rhythm  : Push Groove
Notes   : F# A C# A

...

MIDI export completed
Saved to: output/trappin_phrase.mid
```

The generated MIDI file is written to:

```text
output/trappin_phrase.mid
```

Import the MIDI into FL Studio or any compatible DAW to continue producing.

---

# Documentation

Detailed project documentation is available in the `docs/` directory.

- Architecture
- Composition Engine
- Style Packs
- MIDI Renderer
- Development Guide
- Roadmap
- Changelog

---

# License

This project is currently under active development.
