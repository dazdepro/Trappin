"""
engine/config.py

Central configuration manager for Trappin.
"""

from pathlib import Path


class Config:

    def __init__(self):

        # Project Root
        self.ROOT = Path(__file__).resolve().parent.parent

        # Main Folders
        self.ENGINE = self.ROOT / "engine"
        self.DATA = self.ROOT / "data"
        self.UI = self.ROOT / "ui"
        self.ASSETS = self.ROOT / "assets"
        self.TESTS = self.ROOT / "tests"
        self.DOCS = self.ROOT / "docs"
        self.OUTPUT = self.ROOT / "output"
        self.CONFIG = self.ROOT / "config"
        self.STYLES = self.ROOT / "styles"

        # Configuration Files
        self.SETTINGS = self.CONFIG / "settings.json"
        self.USER_PREFERENCES = self.CONFIG / "user_preferences.json"
        self.LOGGING = self.CONFIG / "logging.json"

    def create_directories(self):
        """
        Create any missing project folders.
        """

        folders = [
            self.DATA,
            self.UI,
            self.ASSETS,
            self.TESTS,
            self.DOCS,
            self.OUTPUT,
            self.CONFIG,
            self.STYLES,
        ]

        for folder in folders:
            folder.mkdir(parents=True, exist_ok=True)


config = Config()