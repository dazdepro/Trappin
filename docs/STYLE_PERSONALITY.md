# Trappin Composer
## Style Personality Specification

---

## Purpose

A Style Personality describes **how a composer thinks**, not merely how music sounds.

Traditional style definitions specify tempo, scales, rhythm density and other musical parameters.

A Style Personality specifies the decision-making tendencies that shape a composition.

The Composition Engine should consult the Style Personality before making musical decisions.

---

# Design Principles

Every personality should:

- Produce recognizable musical behaviour.
- Encourage phrase development.
- Avoid repetitive decision making.
- Preserve stylistic consistency.
- Be completely data-driven.

Adding a new style should require creating a new style definition rather than modifying the Composition Engine.

---

# Personality Categories

## 1. Phrase Behaviour

Defines how the style develops musical ideas.

Examples:

- gradual development
- aggressive development
- repetitive
- highly contrasting
- motif driven

---

## 2. Variation Preference

Defines which variation techniques the style naturally prefers.

Example:

Neighbor

★★★★★

Passing

★★★☆☆

Repeat

★★☆☆☆

Resolve

★★★★★

These preferences guide the Musical Director.

---

## 3. Energy Behaviour

Defines the emotional shape of a phrase.

Example:

Introduce

40

Develop

70

Contrast

90

Resolve

45

Energy influences expression rather than note selection.

---

## 4. Rhythm Behaviour

Defines rhythmic tendencies.

Examples:

- prefers syncopation
- prefers anticipation
- prefers rests
- prefers straight rhythm
- prefers triplets

---

## 5. Motif Behaviour

Defines how ideas evolve.

Examples:

- frequent repetition
- gradual evolution
- strong variation
- delayed repetition

---

## 6. Musical Identity

Describes the recognisable characteristics of the style.

Instead of defining notes, it defines musical behaviour.

Example questions:

- Should this style surprise the listener?
- Should it repeat memorable motifs?
- Should it build tension slowly?
- Should it create strong resolutions?

---

# Design Goal

The Composition Engine should never contain style-specific behaviour.

Instead, it should ask:

"What would this style naturally do?"

The answer should come from the Style Personality.

---

# Long-Term Vision

Future style packs should be created primarily by defining musical behaviour rather than writing Python code.

This allows Trappin Composer to support many distinct compositional personalities while keeping the Composition Engine simple, consistent and extensible.