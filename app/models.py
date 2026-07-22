from sqlalchemy import Column, DateTime, Integer, String, func

from app.database import Base


class Link(Base):
    __tablename__ = "links"

    id = Column(Integer, primary_key=True, index=True)
    kod = Column(String(16), unique=True, index=True, nullable=False)
    url = Column(String(2048), nullable=False)
    tiklama = Column(Integer, default=0, nullable=False)
    olusturma = Column(DateTime(timezone=True), server_default=func.now())

