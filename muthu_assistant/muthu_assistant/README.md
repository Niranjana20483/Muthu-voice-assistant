# Muthu - Voice Assistant

A smart, offline-capable Python voice assistant named **Muthu**.

---

## Folder Structure

```
muthu_assistant/
├── run.bat                  ← Double-click to start Muthu
├── run.py                   ← Main entry point
├── requirements.txt         ← Python dependencies
├── config.json              ← All settings & API keys
├── README.md
└── muthu/
    ├── core/
    │   ├── assistant.py     ← Brain: command routing
    │   └── speech.py        ← Voice input/output
    ├── skills/
    │   ├── datetime_skill.py
    │   ├── weather.py
    │   ├── calculator.py
    │   ├── web_search.py
    │   ├── jokes.py
    │   ├── system_control.py
    │   └── news.py
    └── utils/
        └── helpers.py
```

---

## Quick Start

### Option 1: Double-click (Windows)
Just double-click `run.bat` — it will install dependencies automatically and launch Muthu.

### Option 2: Manual
```bash
pip install -r requirements.txt
python run.py
```

---

## Setup API Keys (Optional but Recommended)

Open `config.json` and fill in your API keys:

| Key | Where to get it | Used for |
|-----|----------------|----------|
| `openweather` | [openweathermap.org](https://openweathermap.org/api) | Weather |
| `newsapi` | [newsapi.org](https://newsapi.org) | News headlines |
| `wolframalpha` | [wolframalpha.com/api](https://products.wolframalpha.com/api) | Smart math/facts |

> Muthu works **without** API keys using fallback features.

---

## What Can Muthu Do?

| Say... | Muthu does... |
|--------|--------------|
| "What time is it" | Tells current time |
| "What's the date" | Tells today's date |
| "What's the weather in Chennai" | Weather report |
| "Tell me a joke" | Random joke |
| "Search for Python tutorials" | Opens Google |
| "Calculate 25 times 4" | Math calculation |
| "What's the news" | Top headlines |
| "Open Notepad" | Opens Notepad |
| "Open YouTube" | Opens in browser |
| "Volume up / Volume down" | Controls volume |
| "Take a screenshot" | Saves screenshot |
| "What is gravity" | Wikipedia summary |
| "Stop / Goodbye" | Exits Muthu |

---

## Requirements

- Python 3.9+
- Windows 10/11
- Microphone
- Internet (for weather, news, search)
