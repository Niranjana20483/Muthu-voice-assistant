"""
jokes.py - Returns a random joke using pyjokes, with a built-in fallback list.
"""

import random
import logging

logger = logging.getLogger(__name__)

# Fallback jokes if pyjokes is unavailable
FALLBACK_JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the programmer quit his job? Because he didn't get arrays.",
    "How do you comfort a JavaScript bug? You console it.",
    "Why do Java developers wear glasses? Because they don't C sharp.",
    "A SQL query walks into a bar, walks up to two tables and asks: Can I join you?",
    "Why was the math book sad? It had too many problems.",
    "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
    "Why don't scientists trust atoms? Because they make up everything!",
    "What do you call a fish without eyes? A fsh.",
    "I would tell you a UDP joke, but you might not get it.",
]

try:
    import pyjokes
    PYJOKES_AVAILABLE = True
except ImportError:
    PYJOKES_AVAILABLE = False
    logger.warning("pyjokes not installed. Using built-in joke list.")


class JokesSkill:

    def tell_joke(self) -> str:
        if PYJOKES_AVAILABLE:
            try:
                joke = pyjokes.get_joke(language="en", category="all")
                return joke
            except Exception as e:
                logger.warning(f"pyjokes failed: {e}")
        return random.choice(FALLBACK_JOKES)
