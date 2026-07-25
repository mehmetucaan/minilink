import secrets
import string
from prometheus_fastapi_instrumentator import Instrumentator
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Link

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MiniLink")
Instrumentator().instrument(app).expose(app)
ALFABE = string.ascii_letters + string.digits


class LinkIstegi(BaseModel):
    url: str


def kod_uret(uzunluk: int = 6) -> str:
    return "".join(secrets.choice(ALFABE) for _ in range(uzunluk))


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def root(db: Session = Depends(get_db)):
    toplam = db.query(Link).count()
    return {"message": "MiniLink calisiyor", "toplam_link": toplam}


@app.post("/shorten")
def kisalt(istek: LinkIstegi, db: Session = Depends(get_db)):
    if not istek.url.startswith(("http://", "https://")):
        raise HTTPException(status_code=400, detail="URL http:// veya https:// ile baslamali")

    kod = kod_uret()
    while db.query(Link).filter(Link.kod == kod).first():
        kod = kod_uret()

    yeni = Link(kod=kod, url=istek.url)
    db.add(yeni)
    db.commit()

    return {"kod": kod, "kisa_url": f"http://localhost:8000/{kod}"}


@app.get("/stats/{kod}")
def istatistik(kod: str, db: Session = Depends(get_db)):
    link = db.query(Link).filter(Link.kod == kod).first()
    if not link:
        raise HTTPException(status_code=404, detail="Kod bulunamadi")
    return {"kod": link.kod, "url": link.url, "tiklama": link.tiklama}


@app.get("/{kod}")
def yonlendir(kod: str, db: Session = Depends(get_db)):
    link = db.query(Link).filter(Link.kod == kod).first()
    if not link:
        raise HTTPException(status_code=404, detail="Kod bulunamadi")

    link.tiklama += 1
    db.commit()

    return RedirectResponse(url=link.url, status_code=307)
