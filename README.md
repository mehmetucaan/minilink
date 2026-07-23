# MiniLink

![CI](https://github.com/mehmetucaan/minilink/actions/workflows/ci.yml/badge.svg)

Kubernetes tabanlı bir URL kısaltma servisi.

Bu proje, bir uygulamanın yazılmasından yayına alınmasına kadar geçen tüm
DevOps sürecini uçtan uca öğrenmek için sıfırdan inşa ediliyor.

## Ne yapar?

Uzun bir URL gönderirsin, kısa bir kod alırsın. Kısa koda gidildiğinde
orijinal adrese yönlendirir ve tıklanma sayısını tutar. Veriler PostgreSQL'de
saklandığı için konteynerler silinse bile kaybolmaz.

## Teknolojiler

| Katman | Araç |
|---|---|
| Uygulama | Python 3.12, FastAPI |
| Veritabanı | PostgreSQL 16 |
| Test | pytest |
| Konteyner | Docker, Docker Compose |
| Orkestrasyon | Kubernetes (planlanan) |
| CI/CD | GitHub Actions (planlanan) |
| İzleme | Prometheus + Grafana (planlanan) |

## Nasıl çalıştırılır?

Gereksinim: Docker ve Docker Compose.

```bash
git clone git@github.com:mehmetucaan/minilink.git
cd minilink
docker compose up -d
```

Uygulama `http://localhost:8000` adresinde çalışır.
İnteraktif API dokümantasyonu: `http://localhost:8000/docs`

Kapatmak için:

```bash
docker compose down
```

## API uç noktaları

| Metot | Yol | Açıklama |
|---|---|---|
| GET | `/health` | Servis durumu |
| GET | `/` | Karşılama + toplam link sayısı |
| POST | `/shorten` | Yeni kısa link oluşturur |
| GET | `/stats/{kod}` | Link istatistikleri |
| GET | `/{kod}` | Orijinal adrese yönlendirir (307) |

### Örnek kullanım

```bash
curl -X POST http://localhost:8000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com"}'
```

Cevap:

```json
{"kod": "aB3xY9", "kisa_url": "http://localhost:8000/aB3xY9"}
```

## Testler

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## Proje yapısı
minilink/
├── app/
│ ├── main.py # API uç noktaları
│ ├── database.py # veritabanı bağlantısı
│ ├── models.py # tablo tanımı
│ └── tests/ # pytest testleri
├── docs/
│ └── gunluk.md # öğrenme notları
├── Dockerfile # uygulama imajı
├── docker-compose.yml # uygulama + veritabanı
└── requirements.txt # Python bağımlılıkları
## Yol haritası

- [x] Aşama 0 — Ortam hazırlığı (WSL2, Git, SSH)
- [x] Aşama 1 — Linux, Git ve ağ temelleri
- [x] Aşama 2 — Uygulama, testler, Docker, PostgreSQL
- [x] Aşama 3 — Kubernetes (kind, Deployment, Service, PVC)
- [x] Aşama 4 — CI/CD (GitHub Actions)
- [ ] Aşama 5 — İzleme (Prometheus + Grafana)
- [ ] Aşama 6 — Dokümantasyon ve demo

## Notlar

Bu proje bir öğrenme projesidir. Geliştirme sürecindeki notlar ve
karşılaşılan sorunların çözümleri `docs/gunluk.md` dosyasında tutuluyor.
