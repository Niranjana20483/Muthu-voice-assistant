"""
assistant.py - The brain of Muthu.
Loads config, initialises the speech engine, and routes commands to skills.
"""

import json
import os
import logging
import sys

from muthu.core.speech import SpeechEngine
from muthu.skills.datetime_skill import DateTimeSkill
from muthu.skills.weather import WeatherSkill
from muthu.skills.calculator import CalculatorSkill
from muthu.skills.web_search import WebSearchSkill
from muthu.skills.jokes import JokesSkill
from muthu.skills.system_control import SystemControlSkill
from muthu.skills.news import NewsSkill
from muthu.utils.helpers import load_config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("muthu.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)


class Assistant:
    """Main orchestrator — listens, understands, and responds."""

    def __init__(self):
        self.config = load_config()
        assistant_cfg = self.config.get("assistant", {})
        settings_cfg = self.config.get("settings", {})
        api_cfg = self.config.get("api_keys", {})

        self.name = assistant_cfg.get("name", "Muthu")
        self.wake_word = assistant_cfg.get("wake_word", "muthu")
        self.timeout = settings_cfg.get("timeout", 5)
        self.phrase_time_limit = settings_cfg.get("phrase_time_limit", 8)
        self.running = False

        # Speech engine
        self.speech = SpeechEngine(assistant_cfg)

        # Skills
        self.datetime_skill = DateTimeSkill()
        self.weather_skill = WeatherSkill(
            api_key=api_cfg.get("openweather", ""),
            default_city=settings_cfg.get("default_city", "Chennai"),
        )
        self.calculator_skill = CalculatorSkill(
            wolfram_id=api_cfg.get("wolframalpha", ""),
        )
        self.web_search_skill = WebSearchSkill()
        self.jokes_skill = JokesSkill()
        self.system_skill = SystemControlSkill()
        self.news_skill = NewsSkill(
            api_key=api_cfg.get("newsapi", ""),
            country=settings_cfg.get("news_country", "in"),
            max_articles=settings_cfg.get("news_max_articles", 5),
        )

        logger.info(f"{self.name} assistant initialised.")

    # ------------------------------------------------------------------ #
    #  Main loop                                                           #
    # ------------------------------------------------------------------ #

    def run(self):
        """Start the main listen-respond loop."""
        self.running = True
        self.speech.speak(
            f"Hello! I am {self.name}, your personal voice assistant. "
            "How can I help you today?"
        )

        while self.running:
            command = self.speech.listen(
                timeout=self.timeout,
                phrase_time_limit=self.phrase_time_limit,
            )
            if command:
                self._handle(command)

    # ------------------------------------------------------------------ #
    #  Command router                                                      #
    # ------------------------------------------------------------------ #

    def _handle(self, command: str):
        """Route a command string to the appropriate skill."""
        logger.info(f"Command received: {command}")

        # ---- Exit -------------------------------------------------------
        if any(w in command for w in ["stop", "exit", "quit", "bye", "goodbye", "shutdown"]):
            self.speech.speak(f"Goodbye! Have a great day!")
            self.running = False
            return

        # ---- Date / Time ------------------------------------------------
        if any(w in command for w in ["time", "clock"]):
            response = self.datetime_skill.get_time()
            self.speech.speak(response)
            return

        if any(w in command for w in ["date", "today", "day"]):
            response = self.datetime_skill.get_date()
            self.speech.speak(response)
            return

        if "day of the week" in command or "what day" in command:
            response = self.datetime_skill.get_day()
            self.speech.speak(response)
            return

        # ---- Weather ----------------------------------------------------
        if "weather" in command:
            city = self._extract_city(command)
            response = self.weather_skill.get_weather(city)
            self.speech.speak(response)
            return

        # ---- News -------------------------------------------------------
        if any(w in command for w in ["news", "headlines", "current events"]):
            response = self.news_skill.get_news()
            self.speech.speak(response)
            return

        # ---- Jokes ------------------------------------------------------
        if any(w in command for w in ["joke", "funny", "make me laugh", "laugh"]):
            response = self.jokes_skill.tell_joke()
            self.speech.speak(response)
            return

        # ---- Calculator -------------------------------------------------
        if any(w in command for w in ["calculate", "what is", "compute", "solve", "math",
                                       "plus", "minus", "times", "divided", "percent",
                                       "square root", "power"]):
            response = self.calculator_skill.calculate(command)
            self.speech.speak(response)
            return

        # ---- Wikipedia --------------------------------------------------
        if any(w in command for w in ["wikipedia", "who is", "tell me about", "what is",
                                       "explain", "define", "meaning of"]):
            response = self.web_search_skill.wikipedia_search(command)
            self.speech.speak(response)
            return

        # ---- Web / YouTube / Google -------------------------------------
        if "open youtube" in command:
            response = self.web_search_skill.open_youtube()
            self.speech.speak(response)
            return

        if "open google" in command:
            response = self.web_search_skill.open_google()
            self.speech.speak(response)
            return

        if any(w in command for w in ["search", "google", "look up", "find"]):
            query = self._extract_search_query(command)
            response = self.web_search_skill.search(query)
            self.speech.speak(response)
            return

        # ---- System controls --------------------------------------------
        if any(w in command for w in ["open notepad", "open calculator", "open paint",
                                       "open chrome", "open browser", "open file manager"]):
            response = self.system_skill.open_app(command)
            self.speech.speak(response)
            return

        if "screenshot" in command or "screen shot" in command:
            response = self.system_skill.take_screenshot()
            self.speech.speak(response)
            return

        if "volume up" in command or "increase volume" in command:
            response = self.system_skill.volume_up()
            self.speech.speak(response)
            return

        if "volume down" in command or "decrease volume" in command:
            response = self.system_skill.volume_down()
            self.speech.speak(response)
            return

        if "mute" in command:
            response = self.system_skill.mute()
            self.speech.speak(response)
            return

        if any(w in command for w in ["battery", "charge", "charging"]):
            response = self.system_skill.battery_status()
            self.speech.speak(response)
            return

        if "cpu" in command or "processor" in command:
            response = self.system_skill.cpu_usage()
            self.speech.speak(response)
            return

        if "memory" in command or "ram" in command:
            response = self.system_skill.memory_usage()
            self.speech.speak(response)
            return

        if any(w in command for w in ["shutdown computer", "shut down", "restart computer",
                                       "restart", "lock computer", "lock screen"]):
            response = self.system_skill.system_power(command)
            self.speech.speak(response)
            return

        # ---- Greeting ---------------------------------------------------
        if any(w in command for w in ["hello", "hi", "hey", "good morning",
                                       "good evening", "good afternoon"]):
            response = self.datetime_skill.greet()
            self.speech.speak(response)
            return

        # ---- Who are you -----------------------------------------------
        if any(w in command for w in ["your name", "who are you", "introduce"]):
            self.speech.speak(
                f"I am {self.name}, your personal voice assistant. "
                "I can help you with time, weather, news, calculations, web searches, and much more!"
            )
            return

        # ---- Help -------------------------------------------------------
        if "help" in command or "what can you do" in command:
            self._say_help()
            return

        # ---- Fallback ---------------------------------------------------
        self.speech.speak(
            "I'm not sure how to help with that. "
            "Try saying 'help' to hear what I can do."
        )

    # ------------------------------------------------------------------ #
    #  Helpers                                                             #
    # ------------------------------------------------------------------ #

    def _extract_city(self, command: str) -> str:
        """Pull a city name out of a weather command."""
        keywords = ["weather in", "weather at", "weather of", "weather for"]
        for kw in keywords:
            if kw in command:
                return command.split(kw)[-1].strip()
        return self.config.get("settings", {}).get("default_city", "Chennai")

    def _extract_search_query(self, command: str) -> str:
        """Strip filler words and return the actual query."""
        for phrase in ["search for", "search", "google", "look up", "find"]:
            if phrase in command:
                return command.replace(phrase, "").strip()
        return command.strip()

    def _say_help(self):
        help_text = (
            "Here are some things you can ask me: "
            "What time is it. What's today's date. "
            "Tell me the weather in Chennai. "
            "Tell me a joke. "
            "Calculate 25 times 4. "
            "Search for Python tutorials. "
            "What is the Eiffel Tower. "
            "Open Notepad. Take a screenshot. "
            "Volume up or volume down. Battery status. "
            "Get the latest news. "
            "Say stop or goodbye to exit."
        )
        self.speech.speak(help_text)
