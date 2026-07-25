git switch -c docs/readme-final
cat > README.md << 'MERHABA'
# MiniLink

![CI](https://github.com/mehmetucaan/minilink/actions/workflows/ci.yml/badge.svg)

Kubernetes uzerinde calisan, uctan uca otomatiklestirilmis bir URL kisaltma servisi.

Bu proje bir uygulamanin yazilmasindan yayina alinmasina kadar gecen tum DevOps
surecini kapsar: konteynerlestirme, orkestrasyon, CI/CD ve izleme.

## Ne yapar?

Uzun bir URL gonderirsin, kisa bir kod alirsin. Kisa koda gidildiginde orijinal
adrese yonlendirir ve tiklanma sayisini tutar. Veriler PostgreSQL'de saklandigi
icin pod'lar veya konteynerler silinse bile kaybolmaz.

## Mimari

Sistemin akis semasi ve CI/CD hatti icin [docs/mimari.md](docs/mimari.md) dosyasina bakin.

Dis trafik Ingress uzerinden gelir, Service iki uygulama pod'u arasinda dagitir,
pod'lar PostgreSQL'e Service adiyla baglanir, veriler PersistentVolume'de kalicidir.
Prometheus pod'lardan metrik toplar, Grafana gorsellastirir.

## Teknolojiler

| Katman | Arac |
|---|---|
| Uygulama | Python 3.12, FastAPI |
| Veritabani | PostgreSQL 16 |
| Test | pytest |
| Konteyner | Docker |
| Orkestrasyon | Kubernetes (kind) |
| Paket yonetimi | Helm |
| CI/CD | GitHub Actions, ghcr.io |
| Izleme | Prometheus, Grafana |

## Izleme

Uygulama /metrics ucundan Prometheus formatinda metrik yayinlar. Grafana uzerinde
istek orani ve toplam istek sayisi canli izlenir.

![Grafana Dashboard](docs/images/grafana-dashboard.png)

![Istek Orani](docs/images/grafana-istek-orani.png)

## Yerelde calistirma (Docker Compose)

    git clone git@github.com:mehmetucaan/minilink.git
    cd minilink
    docker compose up -d

Uygulama: http://localhost:8000
API dokumantasyonu: http://localhost:8000/docs

Kapatmak icin: docker compose down

## Kubernetes'e kurulum

    kind create cluster --name minilink --config k8s/kind-config.yaml

    docker build -t minilink:1.1 .
    kind load docker-image minilink:1.1 --name minilink

    kubectl create secret generic minilink-secret \
      --from-literal=POSTGRES_USER=minilink \
      --from-literal=POSTGRES_PASSWORD=minilink123 \
      --from-literal=POSTGRES_DB=minilink

    kubectl apply -f k8s/postgres.yaml
    kubectl apply -f k8s/app.yaml
    kubectl apply -f k8s/ingress.yaml

## API uc noktalari

| Metot | Yol | Aciklama |
|---|---|---|
| GET | /health | Servis durumu |
| GET | / | Karsilama + toplam link |
| POST | /shorten | Yeni kisa link |
| GET | /stats/{kod} | Link istatistikleri |
| GET | /{kod} | Yonlendirme (307) |
| GET | /metrics | Prometheus metrikleri |

Ornek:

    curl -X POST http://localhost:8000/shorten \
      -H "Content-Type: application/json" \
      -d '{"url": "https://github.com"}'

## Testler

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    pytest -v

## Proje yapisi

    minilink/
    |- app/                  FastAPI uygulamasi ve testler
    |- k8s/                  Kubernetes manifest dosyalari
    |- docs/                 Mimari, gunluk, gorseller
    |- .github/workflows/    CI/CD pipeline
    |- Dockerfile
    |- docker-compose.yml

## Yol haritasi

- [x] Asama 1 - Linux, Git, ag temelleri
- [x] Asama 2 - Uygulama, testler, Docker, PostgreSQL
- [x] Asama 3 - Kubernetes (Deployment, Service, PVC, Ingress)
- [x] Asama 4 - CI/CD (GitHub Actions)
- [x] Asama 5 - Izleme (Prometheus, Grafana)
- [ ] Sonraki: Helm chart, ArgoCD (GitOps), Terraform

## Notlar

Bir ogrenme projesidir. Gelistirme surecindeki notlar ve karsilasilan sorunlarin
cozumleri [docs/gunluk.md](docs/gunluk.md) dosyasinda tutulur.
MERHABA
