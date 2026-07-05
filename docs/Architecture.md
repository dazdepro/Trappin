# TRAPPIN Architecture

This document describes the high-level architecture of the TRAPPIN composition engine.

Rather than generating random MIDI, TRAPPIN separates musical composition from musical rendering using a modular, layered architecture.

---

# Architectural Philosophy

TRAPPIN follows three fundamental principles.

## 1. Composition First

Musical decisions are made before MIDI generation.

Examples:

- Phrase Structure
- Melody Selection
- Musical Intent
- Rhythm
- Register
- Velocity

The MIDI renderer simply converts those decisions into a Standard MIDI File.

---

## 2. Single Responsibility

Each engine has one musical responsibility.

Examples:

| Component | Responsibility |
|-----------|----------------|
| PhraseBuilder | Build phrase structure |
| MelodyGenerator | Generate melodies |
| VariationEngine | Create melodic variations |
| RhythmSelector | Select rhythmic patterns |
| RegisterEngine | Select melodic register |
| VelocityEngine | Generate expressive dynamics |
| MidiWriter | Render MIDI |

---

## 3. Modular Growth

New musical capabilities should be added as independent engines rather than modifying existing ones.

Future examples include:

- Humanizer
- Chord Engine
- Bass Engine
- Countermelody Engine
- AI Composer

---

# System Overview

```text
                 TRAPPIN

            Generator Settings
                    │
                    ▼
              Style Loader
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
           Rhythm Selector
                    │
                    ▼
           Register Engine
                    │
                    ▼
           Velocity Engine
                    │
                    ▼
                  Phrase
                    │
                    ▼
               MIDI Writer
                    │
                    ▼
          Standard MIDI File
                    │
                    ▼
               FL Studio
```

---

# Layered Architecture

The engine is divided into four logical layers.

---

## Layer 1 — Composition

Purpose:

Determine **what** should be played.

Components:

- StyleLoader
- RuleEngine
- PhraseBuilder
- Composer
- MelodyGenerator
- VariationEngine

Output:

A complete musical phrase.

---

## Layer 2 — Musical Expression

Purpose:

Determine **how** the musical idea should be performed.

Components:

- RhythmSelector
- RegisterEngine
- VelocityEngine

Output:

An expressive melody.

---

## Layer 3 — Rendering

Purpose:

Convert musical information into a Standard MIDI File.

Component:

- MidiWriter

Responsibilities:

- Note conversion
- Timing conversion
- Velocity encoding
- Tempo encoding
- MIDI export

---

## Layer 4 — Producer Workflow

Purpose:

Allow generated music to be used in production.

Current:

- FL Studio compatible MIDI

Future:

- Plugin integration
- Batch generation
- Preset management

---

# Data Flow

The composition process follows a one-way pipeline.

```text
Settings
    │
    ▼
Rules
    │
    ▼
Phrase Structure
    │
    ▼
Melody
    │
    ▼
Variation
    │
    ▼
Expression
    │
    ▼
Phrase
    │
    ▼
MIDI
```

Each stage enriches the musical information.

---

# Core Components

## GeneratorSettings

Stores user configuration.

Examples:

- Style
- Root note
- Scale
- Tempo

---

## StyleLoader

Loads a composition style from the style pack.

Examples:

- Atlanta
- Future Drill
- Boom Bap

---

## RuleEngine

Combines settings and style information into composition rules.

The rest of the engine works from these rules.

---

## PhraseBuilder

Creates the overall phrase.

Responsibilities:

- Phrase structure
- Section order
- Musical intent

Example:

```
ABBA
```

---

## Composer

Coordinates phrase construction.

Delegates musical decisions to specialised engines.

---

## MelodyGenerator

Creates a melody pattern.

Uses:

- Style pack
- Scale
- Pattern weights

Output:

A Melody object.

---

## VariationEngine

Produces melodic development.

Techniques include:

- Neighbour notes
- Repetition
- Passing notes
- Resolution

---

## RhythmSelector

Chooses a rhythm pattern based on melody energy.

This process is data-driven.

---

## RegisterEngine

Chooses the melodic register.

Current:

- Style-based octave selection

Future:

- Instrument-aware register
- Mood-aware register

---

## VelocityEngine

Generates expressive note velocities.

Current:

- Energy-based dynamics

Future:

- Intent-aware dynamics
- Accent modelling
- Human performance modelling

---

## MidiWriter

Responsible only for rendering.

It does **not** make musical decisions.

Responsibilities:

- Convert notes to MIDI numbers
- Convert beats to MIDI ticks
- Encode tempo
- Export MIDI

---

# Design Rules

The following rules guide future development.

## Rule 1

Composition engines must never generate MIDI.

---

## Rule 2

Rendering engines must never compose music.

---

## Rule 3

Each engine should have one responsibility.

---

## Rule 4

Musical behaviour should be data-driven whenever possible.

---

## Rule 5

New features should extend the architecture rather than rewrite it.

---

# Current Architecture

Version:

**v1.0.0-alpha**

Implemented:

- Phrase Structure
- Musical Intent
- Melody Generation
- Variation Engine
- Rhythm Selection
- Register Selection
- Velocity Generation
- Rhythm-aware MIDI Export

---

# Future Architecture

Planned engines:

```
Humanizer
        │
        ▼
Phrase Dynamics
        │
        ▼
Chord Engine
        │
        ▼
Bass Engine
        │
        ▼
Countermelody Engine
        │
        ▼
Arrangement Engine
        │
        ▼
AI Composer
```

The current architecture is intentionally designed so these additions can be integrated with minimal changes to the existing composition pipeline.
