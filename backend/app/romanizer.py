import re
from typing import Any

from .glossary import Glossary


DEVANAGARI_PATTERN = re.compile(r"[\u0900-\u097F]")
TOKEN_PATTERN = re.compile(r"[^\s]+")
PUNCTUATION_PATTERN = re.compile(r"(^[^\w\u0900-\u097F]+)|([^ \w\u0900-\u097F]+$)")


class MarathiRomanizer:
    def __init__(self, glossary: Glossary | None = None, engine: Any | None = None) -> None:
        self.glossary = glossary or Glossary()
        self.engine = engine

    def _ensure_engine(self) -> Any | None:
        if self.engine is not None:
            return self.engine

        try:
            from ai4bharat.transliteration import XlitEngine
        except (ImportError, ModuleNotFoundError):
            return None

        try:
            engine = XlitEngine("mr", beam_width=4, rescore=False)
            engine.src_script_type = "indic"
            self.engine = engine
            return engine
        except Exception:
            return None

    @staticmethod
    def _first_romanized_value(value: Any) -> str:
        if isinstance(value, str):
            return value.strip()
        if isinstance(value, list):
            for item in value:
                result = MarathiRomanizer._first_romanized_value(item)
                if result:
                    return result
        if isinstance(value, dict):
            for key in ("mr", "word", "output", "0"):
                if key in value:
                    result = MarathiRomanizer._first_romanized_value(value[key])
                    if result:
                        return result
            for nested in value.values():
                result = MarathiRomanizer._first_romanized_value(nested)
                if result:
                    return result
        return ""

    def _apply_glossary(self, text: str) -> str:
        if not self.glossary.entries:
            return text

        result = text
        targets: list[tuple[str, str]] = []
        for entry in self.glossary.entries:
            if not entry.tm_romanized:
                continue
            for devanagari in (
                entry.tm_devanagari,
                *entry.standard_devanagari,
                *entry.replace_devanagari,
            ):
                if devanagari:
                    targets.append((devanagari, entry.tm_romanized))

        for devanagari, romanized in sorted(set(targets), key=lambda item: len(item[0]), reverse=True):
            if not devanagari:
                continue
            result = re.sub(
                r"(?<![\w\u0900-\u097F])" + re.escape(devanagari) + r"(?![\w\u0900-\u097F])",
                romanized,
                result,
            )
        return result

    def _romanize_word(self, word: str) -> str:
        engine = self._ensure_engine()
        if engine is not None:
            try:
                value = engine.translit_word(word, lang_code="mr", topk=1)
                romanized = self._first_romanized_value(value)
                if romanized and any(char.isascii() for char in romanized):
                    return romanized
            except Exception:
                pass
        return self._fallback_romanize(word)

    @staticmethod
    def _fallback_romanize(word: str) -> str:
        consonants = {
            "क": "ka", "ख": "kha", "ग": "ga", "घ": "gha",
            "च": "cha", "छ": "chha", "ज": "ja", "झ": "jha",
            "ट": "ta", "ठ": "tha", "ड": "da", "ढ": "dha", "ण": "na",
            "त": "ta", "थ": "tha", "द": "da", "ध": "dha", "न": "na",
            "प": "pa", "फ": "pha", "ब": "ba", "भ": "bha", "म": "ma",
            "य": "ya", "र": "ra", "ल": "la", "व": "va",
            "श": "sha", "ष": "sha", "स": "sa", "ह": "ha",
            "ळ": "la",
        }
        vowels = {
            "अ": "a", "आ": "aa", "इ": "i", "ई": "ee", "उ": "u", "ऊ": "oo",
            "ए": "e", "ऐ": "ai", "ओ": "o", "औ": "au",
        }
        matras = {
            "ा": "a", "ि": "i", "ी": "ee", "ु": "u", "ू": "oo",
            "ृ": "ri", "े": "e", "ै": "ai", "ो": "o", "ौ": "au",
        }

        output = ""
        index = 0
        while index < len(word):
            char = word[index]
            if char in consonants:
                consonant = consonants[char]
                next_index = index + 1
                if next_index < len(word) and word[next_index] == "\u094d":
                    output += consonant[:-1]
                    index += 2
                    continue
                if next_index < len(word) and word[next_index] in matras:
                    output += consonant[:-1] + matras[word[next_index]]
                    index += 2
                    continue
                output += consonant
            elif char in vowels:
                output += vowels[char]
            elif char in ("\u0901", "\u0902", "\u093c"):
                pass
            elif char == "\u094d":
                pass
            else:
                output += char
            index += 1
        return output or word

    def romanize(self, text: str) -> str:
        if not text or not text.strip():
            return ""

        glossary_applied = self._apply_glossary(text)
        output: list[str] = []

        for match in re.finditer(r"\S+", glossary_applied):
            token = match.group(0)
            prefix = PUNCTUATION_PATTERN.match(token)
            leading = ""
            trailing = ""

            core = token
            leading_match = re.match(r"^[^\w\u0900-\u097F]+", core)
            if leading_match:
                leading = leading_match.group(0)
                core = core[len(leading):]
            trailing_match = re.search(r"[^\w\u0900-\u097F]+$", core)
            if trailing_match:
                trailing = trailing_match.group(0)
                core = core[: -len(trailing_match.group(0))]

            if not core:
                output.append(token)
            elif re.fullmatch(r"[A-Za-z][A-Za-z0-9'-]*", core):
                output.append(token)
            elif DEVANAGARI_PATTERN.search(core):
                output.append(leading + self._romanize_word(core) + trailing)
            else:
                output.append(token)

        return " ".join(output)
