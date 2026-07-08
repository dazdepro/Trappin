"""
engine/style_loader.py

Loads Composition Styles from the styles folder.
"""

import json

from engine.config import config
from engine.personality_models import (
    EnergyBehaviour,
    MotifBehaviour,
    PhraseBehaviour,
    StylePersonality,
    VariationPreferences,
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

        #
        # Personality is optional to preserve
        # backwards compatibility.
        #

        personality = None

        if "personality" in data:

            personality_data = data["personality"]

            personality = StylePersonality(

                variation=VariationPreferences(
                    **personality_data["variation"]
                ),

                phrase=PhraseBehaviour(
                    **personality_data["phrase"]
                ),

                motif=MotifBehaviour(
                    **personality_data["motif"]
                ),

                energy=EnergyBehaviour(
                    **personality_data["energy"]
                ),

            )

        return CompositionStyle(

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

            personality=personality,

        )