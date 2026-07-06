"""
engine/style_loader.py

Loads Composition Styles from the styles folder
and synchronizes the Performance Engine with the
selected style.
"""

import json

from engine.config import config
from engine.performance.performance_manager import (
    PerformanceManager,
)
from engine.style_models import (
    ArpeggioSettings,
    CompositionStyle,
    HumanizationSettings,
    MelodySettings,
    RhythmSettings,
    TempoSettings,
)


class StyleLoader:
    """Loads composition styles."""

    @staticmethod
    def load(
        style_name: str
    ) -> CompositionStyle:
        """
        Load a composition style and synchronize
        the active performance profile.
        """

        style_file = (
            config.STYLES /
            style_name /
            "style.json"
        )

        if not style_file.exists():

            raise FileNotFoundError(

                f"Style '{style_name}' does not exist."

            )

        with style_file.open(
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        style = CompositionStyle(

            name=data["name"],

            description=data["description"],

            tempo=TempoSettings(
                **data["tempo"]
            ),

            scale_preferences=data[
                "scale_preferences"
            ],

            melody=MelodySettings(
                **data["melody"]
            ),

            rhythm=RhythmSettings(
                **data["rhythm"]
            ),

            arpeggio=ArpeggioSettings(
                **data["arpeggio"]
            ),

            humanization=HumanizationSettings(
                **data["humanization"]
            ),
        )

        #
        # Synchronize the Performance Engine.
        #
        # If no matching performance profile
        # exists, continue using the current
        # profile rather than failing.
        #

        try:

            PerformanceManager.set_profile(
                style.name
            )

        except ValueError:

            pass

        return style