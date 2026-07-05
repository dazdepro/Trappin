"""
engine/style_registry.py

Discovers available Composition Styles.
"""

from engine.config import config


class StyleRegistry:
    """Discovers installed composition styles."""

    @staticmethod
    def list_styles() -> list[str]:
        """
        Return every style folder found in /styles.
        """

        if not config.STYLES.exists():
            return []

        styles = []

        for folder in config.STYLES.iterdir():

            if folder.is_dir():
                styles.append(folder.name)

        return sorted(styles)