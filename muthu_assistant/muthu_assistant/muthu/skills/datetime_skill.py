"""
datetime_skill.py - Handles time, date, day, and greeting responses.
"""

from datetime import datetime


class DateTimeSkill:

    def get_time(self) -> str:
        now = datetime.now()
        hour = now.strftime("%I")          # 12-hour, no leading zero via lstrip
        minute = now.strftime("%M")
        period = now.strftime("%p")        # AM / PM
        return f"The current time is {hour.lstrip('0') or '12'}:{minute} {period}."

    def get_date(self) -> str:
        now = datetime.now()
        return f"Today is {now.strftime('%A, %B %d, %Y')}."

    def get_day(self) -> str:
        return f"Today is {datetime.now().strftime('%A')}."

    def greet(self) -> str:
        hour = datetime.now().hour
        if 5 <= hour < 12:
            period = "Good morning"
        elif 12 <= hour < 17:
            period = "Good afternoon"
        elif 17 <= hour < 21:
            period = "Good evening"
        else:
            period = "Good night"
        return f"{period}! I am Muthu, your voice assistant. How can I help you?"
