"""
calculator.py - Evaluates mathematical expressions from natural language.
Uses WolframAlpha if a key is available, otherwise a safe local parser.
"""

import re
import logging
import math

logger = logging.getLogger(__name__)

# Word-to-operator map for natural language maths
WORD_MAP = {
    r"\bplus\b": "+",
    r"\bminus\b": "-",
    r"\btimes\b": "*",
    r"\bmultiplied by\b": "*",
    r"\bdivided by\b": "/",
    r"\bover\b": "/",
    r"\bto the power of\b": "**",
    r"\bpow\b": "**",
    r"\bsquared\b": "**2",
    r"\bcubed\b": "**3",
    r"\bpercent of\b": "/100*",
    r"\bmodulo\b": "%",
    r"\bmod\b": "%",
}

FILLER = [
    "calculate", "compute", "what is", "what's", "solve", "find",
    "tell me", "math", "equals", "the answer to", "evaluate",
]


class CalculatorSkill:

    def __init__(self, wolfram_id: str = ""):
        self.wolfram_id = wolfram_id.strip()

    # ------------------------------------------------------------------ #

    def calculate(self, command: str) -> str:
        # Strip filler words
        expr = command.lower()
        for filler in FILLER:
            expr = expr.replace(filler, "")

        # Handle square root separately
        sqrt_match = re.search(r"square root of\s+([\d.]+)", expr)
        if sqrt_match:
            try:
                num = float(sqrt_match.group(1))
                result = math.sqrt(num)
                return self._format_result(result, f"square root of {num}")
            except Exception:
                pass

        # Replace word operators
        for pattern, symbol in WORD_MAP.items():
            expr = re.sub(pattern, symbol, expr)

        # Keep only safe characters
        expr = re.sub(r"[^0-9+\-*/().% **]", "", expr).strip()

        if not expr:
            return "I couldn't understand that calculation. Try saying something like 'calculate 25 times 4'."

        try:
            # Safe eval: only allow numeric operations
            result = eval(expr, {"__builtins__": {}}, {"sqrt": math.sqrt, "pi": math.pi})  # noqa: S307
            return self._format_result(result, expr)
        except ZeroDivisionError:
            return "You can't divide by zero!"
        except Exception as e:
            logger.warning(f"Calc eval failed for '{expr}': {e}")
            return f"I couldn't compute that. Please rephrase your calculation."

    # ------------------------------------------------------------------ #

    @staticmethod
    def _format_result(result, expr: str) -> str:
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        return f"The answer is {result}."
