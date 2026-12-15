"""
web_search.py - Google search, Wikipedia summaries, YouTube, and browser controls.
"""

import webbrowser
import urllib.parse
import logging

logger = logging.getLogger(__name__)

# Try to import wikipedia; it's optional
try:
    import wikipedia
    WIKIPEDIA_AVAILABLE = True
except ImportError:
    WIKIPEDIA_AVAILABLE = False
    logger.warning("wikipedia package not installed. Wikipedia lookups will be skipped.")


class WebSearchSkill:

    # ------------------------------------------------------------------ #
    #  Browser shortcuts                                                   #
    # ------------------------------------------------------------------ #

    def open_youtube(self) -> str:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube for you."

    def open_google(self) -> str:
        webbrowser.open("https://www.google.com")
        return "Opening Google."

    def search(self, query: str) -> str:
        if not query:
            return "What would you like me to search for?"
        encoded = urllib.parse.quote_plus(query)
        webbrowser.open(f"https://www.google.com/search?q={encoded}")
        return f"Searching Google for: {query}."

    # ------------------------------------------------------------------ #
    #  Wikipedia                                                           #
    # ------------------------------------------------------------------ #

    def wikipedia_search(self, command: str) -> str:
        if not WIKIPEDIA_AVAILABLE:
            return "The Wikipedia package is not installed. Run: pip install wikipedia"

        # Extract the topic from the command
        topic = self._extract_topic(command)
        if not topic:
            return "What topic would you like me to look up on Wikipedia?"

        try:
            wikipedia.set_lang("en")
            # Get a 2-sentence summary
            summary = wikipedia.summary(topic, sentences=2, auto_suggest=True)
            return summary
        except wikipedia.exceptions.DisambiguationError as e:
            options = ", ".join(e.options[:3])
            return f"That topic is ambiguous. Did you mean: {options}?"
        except wikipedia.exceptions.PageError:
            return f"I couldn't find a Wikipedia page for '{topic}'. Try a different phrase."
        except Exception as e:
            logger.error(f"Wikipedia error: {e}")
            return "I had trouble fetching that from Wikipedia."

    # ------------------------------------------------------------------ #

    def _extract_topic(self, command: str) -> str:
        """Remove filler words and return the search topic."""
        fillers = [
            "wikipedia", "tell me about", "who is", "what is", "what are",
            "explain", "define", "meaning of", "search wikipedia for",
            "look up", "information about", "info on",
        ]
        topic = command.lower()
        for filler in fillers:
            topic = topic.replace(filler, "")
        return topic.strip()
