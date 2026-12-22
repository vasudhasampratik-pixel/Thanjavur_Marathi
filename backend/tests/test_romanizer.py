from pathlib import Path

from app.glossary import Glossary
from app.romanizer import MarathiRomanizer


class FakeXlitEngine:
    def translit_word(self, word: str, lang_code: str, topk: int):
        if word == "आहे":
            return {"mr": "aahe"}
        if word == "आहेत":
            return {"mr": "aahet"}
        if word == "मिरसिंघा":
            return ["mirsingha"]
        if word == "खूप":
            return {"mr": ["khoop"]}
        if word == "तिखट":
            raise RuntimeError("romanization failed")
        if word == "ठेवणे":
            return {"mr": "thevna"}
        return word


def make_romanizer():
    glossary = Glossary.from_json(Path(__file__).resolve().parent.parent / "glossary.json")
    return MarathiRomanizer(glossary=glossary, engine=FakeXlitEngine())


def test_basic_marathi_word_romanization():
    assert make_romanizer().romanize("आहे") == "aahe"


def test_dog_fallback_romanization():
    assert make_romanizer().romanize("कुत्ता") == "kutta"


def test_marathi_sentence_romanization():
    romanizer = make_romanizer()
    assert romanizer.romanize("मिरसिंघा खूप तिखट आहेत") == "mirsingha udhande tikhata aahet"


def test_exact_glossary_devanagari_override():
    assert make_romanizer().romanize("माळ") == "maall"


def test_phrase_glossary_devanagari_override():
    assert make_romanizer().romanize("स्वयंपाकखोली") == "svampaak kholi"


def test_control_stench_phrase_glossary_overrides():
    romanizer = make_romanizer()
    assert romanizer.romanize("घाण आटोप ठेवणे उधांडे कष्ट आहे") == "ghaan atop thevna udhande kashta aahe"


def test_romanization_engine_failure_uses_fallback():
    assert make_romanizer().romanize("तिखट") == "tikhata"


def test_empty_text():
    assert make_romanizer().romanize("") == ""
    assert make_romanizer().romanize("   ") == ""


def test_punctuation_preservation():
    assert make_romanizer().romanize("आहे!") == "aahe!"


def test_inflected_word():
    assert make_romanizer().romanize("पोरी") == "pori"


def test_mixed_devanagari_and_latin_text():
    assert make_romanizer().romanize("आहे fine") == "aahe fine"
