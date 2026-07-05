"""
engine/data_loader.py

Loads JSON data used by Trappin.
"""

import json
from pathlib import Path

from engine.config import config
from engine.models import Scale


class DataLoader:
    """Loads musical data from JSON files."""

    @staticmethod
    def load_json(file_path: Path) -> dict:
        """
        Load a JSON file.
        """

        if not file_path.exists():
            raise FileNotFoundError(f"Could not find {file_path}")

        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def load_scales() -> list[Scale]:
        """
        Load all musical scales.
        """

        data = DataLoader.load_json(config.DATA / "scales.json")

        scales = []

        for item in data["scales"]:
            scales.append(
                Scale(
                    name=item["name"],
                    intervals=item["intervals"]
                )
            )

        return scales