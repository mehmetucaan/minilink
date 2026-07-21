import secrets
import string

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

app = FastAPI(title="MiniLink")

# Gecici depolama: kod -> {url, tiklama}
links = {}

ALFABE = string.ascii_letters + string.digits


class LinkIstegi(BaseModel):
    url: str


def kod_uret(uzunluk: int = 6) -> str:
    return "".join(secrets.choice(ALFABE) for _ in range(uzunluk))


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def root():
    return {"message": "MiniLink calisiyor", "toplam_link": len(links)}


@app.post("/shorten")
def kisalt(istek: LinkIstegi):
    if not istek.url.startswith(("http://", "https://")):
        raise HTTPException(status_code=400, detail="URL http:// veya https:// ile baslamali")

    kod = kod_uret()
    while kod in links:
        kod = kod_uret()

    links[kod] = {"url": istek.url, "tiklama": 0}
    return {"kod": kod, "kisa_url": f"http://localhost:8000/{kod}"}


@app.get("/stats/{kod}")
def istatistik(kod: str):
    if kod not in links:
        raise HTTPException(status_code=404, detail="Kod bulunamadi")
    return {"kod": kod, **links[kod]}


@app.get("/{kod}")
def yonlendir(kod: str):
    if kod not in links:
        raise HTTPException(status_code=404, detail="Kod bulunamadi")

    links[kod]["tiklama"] += 1
    return RedirectResponse(url=links[kod]["url"], status_code=307)
