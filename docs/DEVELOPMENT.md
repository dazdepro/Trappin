# TRAPPIN Development Guide

This document describes the engineering practices, coding standards, and development philosophy used throughout the TRAPPIN project.

The goal is to ensure that every new feature integrates cleanly with the existing architecture while preserving the long-term maintainability of the codebase.

---

# Development Philosophy

TRAPPIN is developed incrementally.

Rather than building large features all at once, every capability is introduced in small, testable stages.

Each stage should leave the project in a working state.

---

# Guiding Principles

## Architecture Before Features

Before implementing a new capability, define where it belongs in the architecture.

Avoid introducing new classes simply to solve an immediate coding problem.

Every new component should represent a meaningful musical concept.

---

## Single Responsibility

Each class should perform one responsibility.

Examples:

| Component | Responsibility |
|----------|----------------|
| PhraseBuilder | Build phrase structure |
| MelodyGenerator | Generate melodies |
| VariationEngine | Modify melodies |
| RegisterEngine | Select melodic register |
| VelocityEngine | Generate dynamics |
| MidiWriter | Export MIDI |

If a class begins performing multiple responsibilities, consider refactoring.

---

## Musical Decisions Stay Inside the Composition Engine

The Composition Engine owns musical decisions.

Examples:

- melody
- rhythm
- register
- velocity
- intent

Rendering components must never invent musical information.

---

## Rendering Never Composes

The MidiWriter converts musical information into MIDI.

It should never:

- choose melodies
- alter rhythm
- change dynamics
- create variation

Its responsibility is encoding only.

---

# Development Workflow

The recommended workflow is:

1. Design
2. Implement
3. Test
4. Commit
5. Document

Every capability should complete this cycle before starting another.

---

# File Updates

During development, entire files are preferred over partial patches.

Reasons:

- easier review
- fewer merge conflicts
- consistent formatting
- simpler testing

---

# Testing

Every feature should be tested immediately after implementation.

Typical workflow:

```bash
python3 sandbox.py
```

Verify:

- console output
- generated phrase
- MIDI export
- FL Studio playback

---

# Git Workflow

Use small, capability-based commits.

Good examples:

```
v1.0.0-alpha.1 - MIDI phrase export

v1.0.0-alpha.2 - Rhythm-aware MIDI rendering

v1.0.0-alpha.3 - Register-aware melody generation

v1.0.0-alpha.4 - Velocity engine
```

Each commit should represent one complete capability.

---

# Branch Strategy

Recommended structure:

```
main

feature/composition-engine

feature/musical-expression

feature/chord-engine

feature/humanizer
```

Large features should be developed in dedicated branches.

---

# Documentation

Documentation is part of development.

Every significant capability should update the relevant documentation.

Documentation should evolve together with the codebase.

---

# Code Style

General recommendations:

- Clear names over clever names.
- One responsibility per class.
- Prefer readability over compactness.
- Avoid unnecessary abstractions.
- Keep methods focused.
- Use descriptive docstrings.

---

# Design Principles

When adding a new engine, ask:

1. Does it represent a musical concept?
2. Does it have one responsibility?
3. Can it evolve independently?
4. Does it preserve the existing architecture?

If the answer is "no", reconsider the design.

---

# Long-Term Goals

The architecture should support future capabilities without major refactoring.

Examples:

- Humanizer
- Phrase Dynamics
- Chord Engine
- Bass Engine
- Countermelody
- Arrangement Engine
- AI Composer

Every new feature should extend the architecture rather than replace it.

---

# Summary

TRAPPIN is developed using an architecture-first philosophy.

The objective is not simply to generate MIDI, but to build a modular composition platform capable of long-term evolution.

---

Document Version : 1.0

Applies To : TRAPPIN v1.0.0-alpha

Status : Living Document
