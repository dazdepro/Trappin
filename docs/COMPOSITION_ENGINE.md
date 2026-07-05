# TRAPPIN Composition Engine

The Composition Engine is the musical heart of TRAPPIN.

Its responsibility is not to generate random notes, but to construct coherent musical phrases by making a sequence of musical decisions.

Each component enriches the musical idea before passing it to the next stage of the composition pipeline.

---

# Philosophy

TRAPPIN approaches composition as a series of musical decisions rather than a single random generation process.

Instead of:

Random Notes

↓

MIDI

TRAPPIN follows:

Phrase Structure

↓

Musical Intent

↓

Melody

↓

Variation

↓

Rhythm

↓

Register

↓

Velocity

↓

Phrase

↓

MIDI

Each stage adds another layer of musical information.

---

# Composition Pipeline

The composition engine follows the pipeline below.

```text
Generator Settings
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
```

The output of one engine becomes the input of the next.

---

# Musical Decision Pipeline

Every engine answers one musical question.

| Engine | Musical Question |
|---------|------------------|
| PhraseBuilder | How should the phrase be organised? |
| Composer | How should the phrase evolve? |
| MelodyGenerator | Which melodic idea should be introduced? |
| VariationEngine | How should the motif develop? |
| RhythmSelector | How should the melody move through time? |
| RegisterEngine | Which register should the melody occupy? |
| VelocityEngine | How should the melody be performed? |
| MidiWriter | How should the composition be encoded as MIDI? |

This separation keeps every component focused on a single musical responsibility.

---

# Phrase Structure

The first musical decision concerns phrase organisation.

TRAPPIN currently supports structures such as:

- ABAB
- ABBA
- AABA
- ABCA

Each section represents a musical idea.

The phrase structure determines how ideas are introduced, repeated and contrasted throughout the phrase.

---

# Musical Intent

Every bar receives a musical intent.

Current intents include:

- Introduce
- Develop
- Contrast
- Resolve

Intent guides later stages of composition.

For example:

- Introduce establishes the motif.
- Develop expands the motif.
- Contrast introduces variation.
- Resolve creates musical closure.

Intent provides the narrative arc of a phrase.

---

# Melody Generation

The MelodyGenerator selects a melody pattern from the active style pack.

Selection is influenced by:

- Style
- Pattern weight
- Scale
- Root note

The selected pattern is converted into musical notes using the current scale.

The result is a Melody object.

---

# Musical Variation

VariationEngine develops existing melodic material instead of generating entirely new ideas.

Current techniques include:

- Neighbour notes
- Repetition
- Passing notes
- Resolution

Variation preserves motif identity while preventing excessive repetition.

---

# Rhythm Selection

Rhythm determines when notes occur.

TRAPPIN separates rhythm from melody.

Rhythm patterns are selected according to melodic energy.

Examples include:

- Straight Trap
- Push Groove
- Late Accent

Because rhythm is data-driven, new rhythmic styles can be introduced without modifying Python code.

---

# Register Selection

Register determines where the melody sits within the musical range.

The RegisterEngine currently performs style-based register selection.

Future versions may consider:

- Instrument
- Mood
- Phrase intent
- Arrangement context

Keeping register separate from MIDI rendering allows composition to remain independent of output format.

---

# Velocity Generation

Velocity represents musical expression.

Rather than assigning one velocity to every note, TRAPPIN generates expressive velocity profiles.

Current implementation uses melodic energy.

Future versions will also consider:

- Musical intent
- Phrase dynamics
- Accent placement
- Human performance modelling

---

# Phrase Assembly

After rhythm, register and velocity have been determined, all information is combined into a complete Phrase.

Each Phrase contains:

- Phrase structure
- Musical intent
- Melody
- Rhythm
- Register
- Velocity

The phrase is now musically complete.

---

# MIDI Rendering

The Composition Engine ends when the Phrase has been created.

The MidiWriter is responsible only for converting the completed phrase into a Standard MIDI File.

It does not generate musical information.

This separation is one of the fundamental architectural principles of TRAPPIN.

---

# Core Design Principles

The Composition Engine follows several principles.

## Composition before Rendering

Musical decisions always occur before MIDI generation.

---

## One Musical Responsibility

Each engine performs one musical task.

This keeps the architecture modular and easy to extend.

---

## Progressive Enrichment

Every engine receives a richer musical object than the previous one.

Pattern

↓

Melody

↓

Variation

↓

Rhythm

↓

Register

↓

Velocity

↓

Phrase

No engine needs to understand the entire composition process.

Each contributes one layer of musical information.

---

## Data-Driven Behaviour

Musical behaviour should be defined by style packs whenever possible.

This allows new musical styles to be created without changing the composition engine.

---

# Future Evolution

The current composition engine provides the foundation for future musical capabilities.

Planned additions include:

- Humanizer
- Phrase Dynamics
- Chord Engine
- Bass Engine
- Countermelody Engine
- Arrangement Engine
- AI Composer

These future systems will extend the existing pipeline rather than replace it.

---

# Summary

TRAPPIN does not generate random melodies.

It constructs musical phrases by making a sequence of independent musical decisions.

This layered approach makes the engine modular, extensible and capable of supporting increasingly sophisticated forms of computer-assisted composition.

---

Document Version : 1.0

Applies To : TRAPPIN v1.0.0-alpha

Status : Active Development