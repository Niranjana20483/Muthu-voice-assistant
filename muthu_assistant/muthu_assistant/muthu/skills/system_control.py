"""
system_control.py - Opens apps, controls volume, takes screenshots, and monitors system stats.
All operations are Windows-compatible.
"""

import os
import subprocess
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

# Optional imports — degrade gracefully
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False
    logger.warning("psutil not installed. Battery/CPU/RAM info unavailable.")

try:
    import pyautogui
    PYAUTOGUI_AVAILABLE = True
except ImportError:
    PYAUTOGUI_AVAILABLE = False
    logger.warning("pyautogui not installed. Screenshots and volume control unavailable.")


APP_MAP = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "browser": "start msedge",
    "file manager": "explorer.exe",
    "task manager": "taskmgr.exe",
    "word": "winword",
    "excel": "excel",
}


class SystemControlSkill:

    # ------------------------------------------------------------------ #
    #  App launcher                                                        #
    # ------------------------------------------------------------------ #

    def open_app(self, command: str) -> str:
        command = command.lower()
        for key, exe in APP_MAP.items():
            if key in command:
                try:
                    if exe.startswith("start "):
                        os.system(exe)
                    else:
                        subprocess.Popen(exe, shell=True)  # noqa: S603
                    return f"Opening {key.capitalize()}."
                except Exception as e:
                    logger.error(f"Failed to open {key}: {e}")
                    return f"I couldn't open {key}. Make sure it's installed."
        return "I don't know how to open that application."

    # ------------------------------------------------------------------ #
    #  Screenshot                                                          #
    # ------------------------------------------------------------------ #

    def take_screenshot(self) -> str:
        if not PYAUTOGUI_AVAILABLE:
            return "pyautogui is not installed. Run: pip install pyautogui"
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            screenshot_dir = os.path.join(os.path.expanduser("~"), "Pictures")
            os.makedirs(screenshot_dir, exist_ok=True)
            path = os.path.join(screenshot_dir, filename)
            pyautogui.screenshot(path)
            return f"Screenshot saved to your Pictures folder as {filename}."
        except Exception as e:
            logger.error(f"Screenshot error: {e}")
            return "I couldn't take a screenshot."

    # ------------------------------------------------------------------ #
    #  Volume control (Windows)                                            #
    # ------------------------------------------------------------------ #

    def volume_up(self) -> str:
        if not PYAUTOGUI_AVAILABLE:
            return "pyautogui is not installed."
        try:
            for _ in range(5):
                pyautogui.press("volumeup")
            return "Volume increased."
        except Exception as e:
            logger.error(f"Volume up error: {e}")
            return "I couldn't change the volume."

    def volume_down(self) -> str:
        if not PYAUTOGUI_AVAILABLE:
            return "pyautogui is not installed."
        try:
            for _ in range(5):
                pyautogui.press("volumedown")
            return "Volume decreased."
        except Exception as e:
            logger.error(f"Volume down error: {e}")
            return "I couldn't change the volume."

    def mute(self) -> str:
        if not PYAUTOGUI_AVAILABLE:
            return "pyautogui is not installed."
        try:
            pyautogui.press("volumemute")
            return "Volume muted."
        except Exception as e:
            logger.error(f"Mute error: {e}")
            return "I couldn't mute the volume."

    # ------------------------------------------------------------------ #
    #  System stats                                                        #
    # ------------------------------------------------------------------ #

    def battery_status(self) -> str:
        if not PSUTIL_AVAILABLE:
            return "psutil is not installed. Run: pip install psutil"
        try:
            battery = psutil.sensors_battery()
            if battery is None:
                return "I couldn't detect a battery. You may be on a desktop PC."
            percent = round(battery.percent)
            plugged = "plugged in and charging" if battery.power_plugged else "on battery"
            return f"Battery is at {percent} percent and {plugged}."
        except Exception as e:
            logger.error(f"Battery error: {e}")
            return "I couldn't get the battery status."

    def cpu_usage(self) -> str:
        if not PSUTIL_AVAILABLE:
            return "psutil is not installed."
        try:
            usage = psutil.cpu_percent(interval=1)
            return f"CPU usage is currently {usage} percent."
        except Exception as e:
            logger.error(f"CPU error: {e}")
            return "I couldn't get CPU usage."

    def memory_usage(self) -> str:
        if not PSUTIL_AVAILABLE:
            return "psutil is not installed."
        try:
            mem = psutil.virtual_memory()
            used = round(mem.used / (1024 ** 3), 1)
            total = round(mem.total / (1024 ** 3), 1)
            percent = mem.percent
            return f"RAM usage is {used} GB out of {total} GB, which is {percent} percent."
        except Exception as e:
            logger.error(f"Memory error: {e}")
            return "I couldn't get memory usage."

    # ------------------------------------------------------------------ #
    #  Power options                                                       #
    # ------------------------------------------------------------------ #

    def system_power(self, command: str) -> str:
        if "shutdown" in command:
            os.system("shutdown /s /t 10")
            return "Shutting down your computer in 10 seconds."
        if "restart" in command:
            os.system("shutdown /r /t 10")
            return "Restarting your computer in 10 seconds."
        if "lock" in command:
            os.system("rundll32.exe user32.dll,LockWorkStation")
            return "Locking your screen."
        return "I didn't understand the power command."
