import json
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class GlossaryEntry:
    english: str
    english_variants: tuple[str, ...]
    standard_devanagari: tuple[str, ...]
    standard_romanized: tuple[str, ...]
    tm_devanagari: str
    tm_romanized: str
    replace_devanagari: tuple[str, ...]
    replace_romanized: tuple[str, ...]


@dataclass(frozen=True)
class GlossaryResult:
    translation: str
    matched_english_terms: tuple[str, ...]
    replacements: tuple[dict[str, str], ...]
    applied: bool


def _normalize(text: str) -> str:
    return unicodedata.normalize("NFKC", text).strip().casefold()


def _as_string_tuple(value: object) -> tuple[str, ...]:
    if not isinstance(value, list):
        return ()
    return tuple(str(item).strip() for item in value if isinstance(item, str) and item.strip())


class Glossary:
    def __init__(self, entries: list[GlossaryEntry] | None = None) -> None:
        self.entries = entries or []
        sorted_entries = sorted(
            self.entries,
            key=lambda entry: len(_normalize(entry.english)),
            reverse=True,
        )
        self._input_patterns = [
            (
                entry,
                re.compile(
                    r"(?<!\w)(" + "|".join(
                        re.escape(_normalize(term))
                        for term in (entry.english, *entry.english_variants)
                        if term
                    ) + r")(?!\w)",
                    re.IGNORECASE,
                ),
            )
            for entry in sorted_entries
        ]

    @classmethod
    def from_json(cls, path: str | Path) -> "Glossary":
        with Path(path).open("r", encoding="utf-8") as glossary_file:
            data = json.load(glossary_file)

        entries: list[GlossaryEntry] = []
        for item in data.get("entries", []):
            if not isinstance(item, dict):
                continue

            english = str(item.get("english", "")).strip()
            tm_devanagari = str(item.get("tm_devanagari", "")).strip()
            tm_romanized = str(item.get("tm_romanized", "")).strip()
            if not english or not (tm_devanagari or tm_romanized):
                continue

            standard = item.get("standard", {})
            replace = item.get("replace", {})
            if not isinstance(standard, dict):
                standard = {}
            if not isinstance(replace, dict):
                replace = {}

            standard_devanagari = _as_string_tuple(standard.get("devanagari"))
            standard_romanized = _as_string_tuple(standard.get("romanized"))
            replace_devanagari = _as_string_tuple(replace.get("devanagari"))
            replace_romanized = _as_string_tuple(replace.get("romanized"))

            entries.append(
                GlossaryEntry(
                    english=english,
                    english_variants=tuple(
                        str(value).strip()
                        for value in item.get("english_variants", [])
                        if isinstance(value, str) and value.strip()
                    ),
                    standard_devanagari=standard_devanagari,
                    standard_romanized=standard_romanized,
                    tm_devanagari=tm_devanagari,
                    tm_romanized=tm_romanized,
                    replace_devanagari=replace_devanagari,
                    replace_romanized=replace_romanized,
                )
            )

        return cls(entries)

    def apply(self, source_text: str, translation: str) -> GlossaryResult:
        matched_entries: list[GlossaryEntry] = []
        normalized_source = unicodedata.normalize("NFKC", source_text)

        for entry, pattern in self._input_patterns:
            if pattern.search(normalized_source):
                matched_entries.append(entry)

        replacements: list[dict[str, str]] = []
        result = unicodedata.normalize("NFKC", translation)
        applied = False

        for entry in matched_entries:
            entry_applied = False
            targets = (
                *entry.replace_devanagari,
                *entry.standard_devanagari,
            )
            for source in targets:
                if source and source in result:
                    result = result.replace(source, entry.tm_devanagari)
                    applied = True
                    entry_applied = True

            roman_targets = (
                *entry.replace_romanized,
                *entry.standard_romanized,
            )
            for source in roman_targets:
                if source and re.search(r"(?<![A-Za-z0-9])" + re.escape(source) + r"(?![A-Za-z0-9])", result, re.IGNORECASE):
                    result = re.sub(
                        r"(?<![A-Za-z0-9])" + re.escape(source) + r"(?![A-Za-z0-9])",
                        entry.tm_romanized,
                        result,
                        flags=re.IGNORECASE,
                    )
                    applied = True
                    entry_applied = True

            if entry_applied and (entry.tm_devanagari or entry.tm_romanized):
                replacements.append(
                    {
                        "english": entry.english,
                        "standard": entry.standard_devanagari[0] if entry.standard_devanagari else (
                            entry.standard_romanized[0] if entry.standard_romanized else ""
                        ),
                        "dialect": entry.tm_devanagari or entry.tm_romanized,
                    }
                )

        return GlossaryResult(
            translation=result,
            matched_english_terms=tuple(entry.english for entry in matched_entries),
            replacements=tuple(replacements),
            applied=applied,
        )
