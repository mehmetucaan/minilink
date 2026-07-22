from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    cevap = client.get("/health")
    assert cevap.status_code == 200
    assert cevap.json() == {"status": "ok"}


def test_kok():
    cevap = client.get("/")
    assert cevap.status_code == 200
    assert "toplam_link" in cevap.json()


def test_link_kisalt():
    cevap = client.post("/shorten", json={"url": "https://github.com"})
    assert cevap.status_code == 200
    assert "kod" in cevap.json()


def test_gecersiz_url():
    cevap = client.post("/shorten", json={"url": "gecersiz"})
    assert cevap.status_code == 400


def test_yonlendirme():
    olustur = client.post("/shorten", json={"url": "https://example.com"})
    kod = olustur.json()["kod"]
    cevap = client.get(f"/{kod}", follow_redirects=False)
    assert cevap.status_code == 307
    assert cevap.headers["location"] == "https://example.com"


def test_olmayan_kod():
    cevap = client.get("/yokboyle")
    assert cevap.status_code == 404
