"""
Muthu Voice Assistant - Entry Point
Run this file to start Muthu: python run.py
"""

import sys
import os

# Ensure the project root is on the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from muthu.core.assistant import Assistant


def main():
    print("=" * 50)
    print("       MUTHU VOICE ASSISTANT")
    print("=" * 50)
    assistant = Assistant()
    assistant.run()


if __name__ == "__main__":
    main()
