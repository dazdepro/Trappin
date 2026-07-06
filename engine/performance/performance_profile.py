"""
engine/performance/performance_profile.py

Defines a performance profile used by the
Performance Engine.

A performance profile describes how a generated
composition should be performed rather than
what notes should be played.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class PerformanceProfile:
    """
    Defines expressive playback settings for
    the Performance Engine.
    """

    #
    # Identity
    #

    name: str

    #
    # Groove
    #

    groove: str

    groove_strength: float = 1.0

    #
    # Timing
    #

    timing_humanize: int = 4

    swing: float = 0.0

    #
    # Dynamics
    #

    velocity_variation: int = 5

    bar_start_accent: int = 8

    downbeat_accent: int = 4

    #
    # Future Performance Features
    #

    legato: float = 0.0

    staccato: float = 0.0

    ghost_note_probability: float = 0.0

    phrase_dynamics: float = 0.0