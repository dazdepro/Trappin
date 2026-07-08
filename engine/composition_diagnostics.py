"""
engine/composition/composition_diagnostics.py

Development diagnostics for the
Composition Engine.

This module records high-level musical
decisions during phrase generation without
affecting composition behaviour.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class DiagnosticEntry:
    """
    Represents one musical decision.
    """

    bar: int

    intent: str

    energy: str

    variation: str

    tension: str


class CompositionDiagnostics:
    """
    Records musical decisions made during
    phrase generation.
    """

    def __init__(self):

        self._entries: list[DiagnosticEntry] = []

    def record(
        self,
        *,
        bar: int,
        intent: str,
        energy: str,
        variation: str,
        tension: str,
    ) -> None:
        """
        Store a diagnostic entry.
        """

        self._entries.append(

            DiagnosticEntry(

                bar=bar,

                intent=intent,

                energy=energy,

                variation=variation,

                tension=tension,

            )

        )

    def entries(self) -> list[DiagnosticEntry]:
        """
        Return every recorded decision.
        """

        return self._entries.copy()

    def clear(self) -> None:
        """
        Remove all recorded entries.
        """

        self._entries.clear()