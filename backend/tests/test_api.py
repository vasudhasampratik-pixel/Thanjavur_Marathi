from dataclasses import dataclass

from fastapi.testclient import TestClient

from app.config import Settings
from app.auth import AuthenticationError
from app.model import ModelNotReadyError
from app.main import create_app
from app.quota import QuotaExceededError
from app.glossary import Glossary
from pathlib import Path


@dataclass
class FakeModel:
    ready: bool = True

    def translate(self, text: str) -> str:
        return f"translated: {text}"


class FakeUsageStore:
    def __init__(self, limit: int = 20):
        self.limit = limit
        self.counts: dict[str, int] = {}

    def reserve(self, uid: str):
        count = self.counts.get(uid, 0)
        if count >= self.limit:
            raise QuotaExceededError("Daily translation limit reached.")
        count += 1
        self.counts[uid] = count
        return {"used": count, "limit": self.limit, "remaining": self.limit - count, "date": "2026-09-17"}


def test_glossary_replaces_standard_marathi_word_only():
    glossary = Glossary.from_json(Path(__file__).resolve().parent.parent / "glossary.json")
    result = glossary.apply(
        "Open the door and enter.",
        "दरवाजा उघडा आणि आत जा.",
    )
    assert result.translation == "कवाड उघडा आणि आत जा."
    assert result.matched_english_terms == ("door",)
    assert result.applied is True


def test_glossary_does_not_match_door_in_doorstep():
    glossary = Glossary.from_json(Path(__file__).resolve().parent.parent / "glossary.json")
    result = glossary.apply(
        "A doorstep is wet.",
        "दरवाजा पायरी ओली आहे.",
    )
    assert result.translation == "दरवाजा पायरी ओली आहे."
    assert result.matched_english_terms == ()
    assert result.applied is False


def test_glossary_replaces_necklace_and_sweet():
    glossary = Glossary.from_json(Path(__file__).resolve().parent.parent / "glossary.json")
    result = glossary.apply(
        "The necklace is sweet.",
        "हार गोड आहे.",
    )
    assert result.translation == "माळ गुलचीट आहे."
    assert result.applied is True


def test_glossary_replaces_inflected_toy_children_and_jealousy():
    glossary = Glossary.from_json(Path(__file__).resolve().parent.parent / "glossary.json")
    result = glossary.apply(
        "I fear the girls are playing with the toy and the children are jealous of her",
        "मला भेहें वाटते की ती पोरी खेळण्यांशी खेळत आहे आणि मुलांना तिचा इर्ष्या होत आहे",
    )
    assert result.translation == "मला भेहें वाटते की ती पोरी बावोळी खेळत आहे आणि लेंकर तिचा झ्ल्कापण होत आहे"
    assert result.applied is True


def make_client(model=None, store=None):
    app = create_app(
        settings=Settings(allowed_origins=("http://testserver",)),
        model=model or FakeModel(),
        usage_store=store or FakeUsageStore(),
        load_model=False,
    )
    return TestClient(app)


def test_health_endpoint_reports_model_state():
    response = make_client().get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "modelReady": True}


def test_github_pages_origin_is_allowed_by_default():
    client = make_client()
    response = client.options(
        "/translate",
        headers={
            "Origin": "https://vasudhasampratik-pixel.github.io",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "https://vasudhasampratik-pixel.github.io"


def test_missing_and_invalid_tokens_are_rejected(monkeypatch):
    client = make_client()
    assert client.post("/translate", json={"text": "hello"}).status_code == 401
    monkeypatch.setattr("app.main.verify_bearer_token", lambda _: (_ for _ in ()).throw(AuthenticationError("bad")))
    assert client.post("/translate", headers={"Authorization": "Bearer bad"}, json={"text": "hello"}).status_code == 401


def test_valid_translation_attaches_quota(monkeypatch):
    monkeypatch.setattr("app.main.verify_bearer_token", lambda _: "user-a")
    response = make_client().post("/translate", headers={"Authorization": "Bearer token"}, json={"text": "hello"})
    assert response.status_code == 200
    assert response.json()["translation"] == "translated: hello"
    assert "romanizedText" in response.json()
    assert response.json()["usage"]["remaining"] == 19


def test_empty_and_overlong_text_are_rejected():
    client = make_client()
    assert client.post("/translate", json={"text": " "}).status_code == 400
    assert client.post("/translate", json={"text": "x" * 501}).status_code == 400


def test_quota_at_limit_is_rejected(monkeypatch):
    monkeypatch.setattr("app.main.verify_bearer_token", lambda _: "user-a")
    store = FakeUsageStore()
    store.counts["user-a"] = 20
    response = make_client(store=store).post("/translate", headers={"Authorization": "Bearer token"}, json={"text": "hello"})
    assert response.status_code == 429
    assert response.json()["error"]["code"] == "daily_limit_reached"


def test_model_not_ready_is_reported(monkeypatch):
    monkeypatch.setattr("app.main.verify_bearer_token", lambda _: "user-a")
    response = make_client(model=FakeModel(ready=False)).post("/translate", headers={"Authorization": "Bearer token"}, json={"text": "hello"})
    assert response.status_code == 503
