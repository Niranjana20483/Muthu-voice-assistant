"""
helpers.py - Shared utility functions used across the Muthu assistant.
"""

import json
import os
import logging

logger = logging.getLogger(__name__)

# Config file is always at the project root (one level above muthu/)
_CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),  # muthu/utils/
    "..", "..",                                   # → project root
    "config.json",
)


def load_config() -> dict:
    """
    Load and return the config.json as a dictionary.
    Returns an empty dict and logs a warning if the file is missing or malformed.
    """
    path = os.path.normpath(_CONFIG_PATH)
    if not os.path.isfile(path):
        logger.warning(f"config.json not found at {path}. Using defaults.")
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            config = json.load(f)
        logger.info("config.json loaded successfully.")
        return config
    except json.JSONDecodeError as e:
        logger.error(f"config.json is not valid JSON: {e}")
        return {}
    except Exception as e:
        logger.error(f"Failed to read config.json: {e}")
        return {}


def clean_text(text: str) -> str:
    """Strip extra whitespace from a string."""
    return " ".join(text.split())


def title_case(text: str) -> str:
    """Convert a string to title case."""
    return text.strip().title()


def format_list(items: list, conjunction: str = "and") -> str:
    """
    Convert a list to a readable English string.
    ['a', 'b', 'c'] → 'a, b, and c'
    """
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} {conjunction} {items[1]}"
    return ", ".join(items[:-1]) + f", {conjunction} {items[-1]}"


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Clamp a numeric value between minimum and maximum."""
    return max(minimum, min(value, maximum))
