"""
speech.py - Handles all voice input (Speech-to-Text) and output (Text-to-Speech).

Uses pyttsx3 for TTS (fully offline).
Uses SpeechRecognition with sounddevice/soundfile as the audio backend
so PyAudio is NOT required (works on Python 3.14+).
"""

import io
import logging
import threading

import pyttsx3
import speech_recognition as sr

logger = logging.getLogger(__name__)

# sounddevice + soundfile replace pyaudio as the microphone backend
try:
    import sounddevice as sd
    import soundfile as sf
    import numpy as np
    SD_AVAILABLE = True
except ImportError:
    SD_AVAILABLE = False
    logger.warning(
        "sounddevice/soundfile not installed. "
        "Voice input will be disabled. Run: pip install sounddevice soundfile numpy"
    )


class SpeechEngine:
    """Manages TTS and STT for Muthu — no PyAudio required."""

    def __init__(self, config: dict):
        self.config = config
        self.recognizer = sr.Recognizer()
        self.tts_engine = None
        self._tts_lock = threading.Lock()
        self._init_tts(config)

    # ------------------------------------------------------------------ #
    #  Text-to-Speech (pyttsx3 — fully offline)                           #
    # ------------------------------------------------------------------ #

    def _init_tts(self, config: dict):
        try:
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty("rate", config.get("voice_rate", 180))
            self.tts_engine.setProperty("volume", config.get("voice_volume", 1.0))
            self._set_voice(config.get("voice_gender", "male"))
            logger.info("TTS engine initialised.")
        except Exception as e:
            logger.error(f"TTS init failed: {e}")

    def _set_voice(self, gender: str):
        try:
            voices = self.tts_engine.getProperty("voices")
            for voice in voices:
                name = voice.name.lower()
                if gender == "female" and any(k in name for k in ("female", "zira", "hazel")):
                    self.tts_engine.setProperty("voice", voice.id)
                    return
                if gender == "male" and any(k in name for k in ("male", "david", "mark", "george")):
                    self.tts_engine.setProperty("voice", voice.id)
                    return
            if voices:
                self.tts_engine.setProperty("voice", voices[0].id)
        except Exception as e:
            logger.warning(f"Could not set voice gender: {e}")

    def speak(self, text: str):
        """Speak text aloud and print it to the console."""
        print(f"\n[Muthu]: {text}")
        if self.tts_engine is None:
            return
        try:
            with self._tts_lock:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
        except Exception as e:
            logger.error(f"TTS speak error: {e}")

    # ------------------------------------------------------------------ #
    #  Speech-to-Text via sounddevice (no PyAudio)                        #
    # ------------------------------------------------------------------ #

    def listen(self, timeout: int = 5, phrase_time_limit: int = 8) -> str:
        """
        Record audio with sounddevice, convert to WAV in memory,
        then recognise with Google STT.
        Returns the recognised text (lowercase) or an empty string.
        """
        if not SD_AVAILABLE:
            self.speak(
                "Voice input is not available because sounddevice is not installed. "
                "Please run: pip install sounddevice soundfile numpy"
            )
            return self._fallback_text_input()

        try:
            sample_rate = 16000
            print("\n[Muthu]: Listening...")

            # Record audio
            recording = sd.rec(
                int(phrase_time_limit * sample_rate),
                samplerate=sample_rate,
                channels=1,
                dtype="int16",
            )
            sd.wait()

            # Convert numpy array → in-memory WAV → AudioData
            wav_buffer = io.BytesIO()
            sf.write(wav_buffer, recording, sample_rate, format="WAV", subtype="PCM_16")
            wav_buffer.seek(0)

            with sr.AudioFile(wav_buffer) as source:
                audio = self.recognizer.record(source)

            text = self.recognizer.recognize_google(audio, language="en-IN")
            print(f"[You]: {text}")
            return text.lower().strip()

        except sr.UnknownValueError:
            self.speak("Sorry, I didn't catch that. Could you repeat?")
            return ""
        except sr.RequestError as e:
            logger.error(f"Google STT error: {e}")
            self.speak("I'm having trouble reaching the speech service. Check your internet.")
            return ""
        except Exception as e:
            logger.error(f"Listen error: {e}")
            return ""

    # ------------------------------------------------------------------ #
    #  Fallback: typed input when microphone is unavailable               #
    # ------------------------------------------------------------------ #

    @staticmethod
    def _fallback_text_input() -> str:
        """Read a command from the keyboard when voice input is unavailable."""
        try:
            text = input("[Type command]: ").strip().lower()
            return text
        except (EOFError, KeyboardInterrupt):
            return "stop"
