# TRAPPIN Style Packs

Style Packs define the musical vocabulary used by the TRAPPIN composition engine.

Rather than embedding musical information directly into Python code, TRAPPIN loads styles from external JSON files.

This allows new musical styles to be created without modifying the composition engine.

---

# Philosophy

The composition engine should understand musical rules.

Style Packs should define musical content.

The engine answers:

- How should music be composed?

A Style Pack answers:

- What musical material is available?

This separation allows the same engine to compose many different styles of music.

---

# Directory Structure

Every style lives inside its own directory.

Example:

```text
styles/

└── Atlanta/
    ├── style.json
    ├── melody_patterns.json
    └── rhythm_patterns.json
```

Future examples:

```text
styles/

Atlanta/
Drill/
BoomBap/
LoFi/
TrapSoul/
```

Each style follows the same structure.

---

# style.json

The style definition contains high-level musical information.

Typical information includes:

- Style name
- Tempo range
- Available phrase structures
- Default scale
- Musical mood

Example:

```json
{
  "name": "Atlanta",
  "tempo": 145
}
```

Future versions may include:

- preferred register
- default instruments
- swing amount
- humanization profile

---

# melody_patterns.json

This file defines reusable melodic ideas.

Example:

```json
{
  "patterns": [
    {
      "name": "Bounce A",
      "weight": 10,
      "bars": 1,
      "energy": "medium",
      "degrees": [1, 3, 5, 3]
    }
  ]
}
```

---

## Melody Pattern Fields

### name

Unique pattern name.

Example:

```
Bounce A
```

---

### weight

Controls selection probability.

Higher values increase the likelihood that a pattern will be selected.

---

### bars

Number of bars represented by the pattern.

Current version:

```
1
```

Future versions may support longer phrases.

---

### energy

Describes the musical energy of the pattern.

Current values:

- low
- medium
- high

Energy influences rhythm selection and expressive performance.

---

### degrees

Scale degrees used to build the melody.

Example:

```
[1, 3, 5, 3]
```

These degrees are converted into notes using the selected musical scale.

---

# rhythm_patterns.json

Defines reusable rhythmic ideas.

Example:

```json
[
  {
    "name": "Push Groove",
    "energy": "medium",
    "beats": [0.0, 1.5, 2.0, 3.0],
    "weight": 25
  }
]
```

---

## Rhythm Pattern Fields

### name

Human-readable rhythm name.

---

### energy

Indicates which melodic energy level the rhythm best matches.

---

### beats

Beat positions within one bar.

Example:

```
0.0
1.5
2.0
3.0
```

These beat positions are converted into MIDI timing by the MidiWriter.

---

### weight

Selection probability.

Higher values increase the likelihood of being chosen.

---

# Loading Process

The engine loads style data in several stages.

```text
StyleLoader
      │
      ▼
style.json
      │
      ▼
PatternLoader
      │
      ├── melody_patterns.json
      └── rhythm_patterns.json
```

The composition engine then combines these resources during phrase generation.

---

# Current Style

Current implementation includes:

```
Atlanta
```

The engine architecture supports multiple styles without modification.

---

# Creating a New Style

Creating a new style requires:

1. Create a new folder.

```
styles/MyStyle/
```

2. Add:

- style.json
- melody_patterns.json
- rhythm_patterns.json

3. Register the style if required by the loader.

No changes should be necessary to the composition engine.

---

# Best Practices

A good Style Pack should:

- contain varied melodic ideas
- balance low, medium and high energy patterns
- include complementary rhythms
- avoid duplicate motifs
- maintain a consistent musical identity

---

# Future Extensions

Future Style Packs may define:

- chord patterns
- bass patterns
- counter-melodies
- articulation profiles
- swing profiles
- humanization settings
- instrument recommendations

The goal is to keep musical content inside Style Packs while the composition engine remains style-independent.

---

Document Version : 1.0

Applies To : TRAPPIN v1.0.0-alpha

Status : Active Development