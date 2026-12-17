
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Import the application
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from app import app

client = TestClient(app)


# Check homepage
def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "MekaWAF" in response.text


# Test all three detection modes
@pytest.mark.parametrize("mode", ["rules", "ml", "hybrid"])
@pytest.mark.parametrize("payload, expected", [
    ("Hello world", 200),
    ("Привет, как дела?", 200),
    ("Салам Кыргызстан", 200),
    ("O'Connor", 200),
    ("' OR '1'='1", 403),
    ("<script>alert(1)</script>", 403)
])
def test_detection(mode, payload, expected):
    response = client.post("/search", data={
        "payload": payload,
        "mode": mode
    })

    assert response.status_code == expected


# Check invalid input
def test_empty_input():
    response = client.post("/search", data={
        "payload": " ",
        "mode": "hybrid"
    })

    assert response.status_code == 400


def test_invalid_mode():
    response = client.post("/search", data={
        "payload": "Hello",
        "mode": "unknown"
    })

    assert response.status_code == 400


def test_long_input():
    response = client.post("/search", data={
        "payload": "a" * 2001,
        "mode": "hybrid"
    })

    assert response.status_code == 400
