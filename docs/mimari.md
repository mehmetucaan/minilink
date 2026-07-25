# MiniLink Mimarisi

## Sistem akışı

```mermaid
flowchart TD
    User([Kullanıcı]) -->|HTTP| Ingress[Ingress Controller]
    Ingress -->|/health, /shorten, /kod| Service[minilink Service]
    Service --> Pod1[minilink Pod 1]
    Service --> Pod2[minilink Pod 2]
    Pod1 -->|postgres:5432| DB[(PostgreSQL)]
    Pod2 -->|postgres:5432| DB
    DB -.->|kalıcı veri| PVC[PersistentVolume]

    Prometheus[Prometheus] -.->|/metrics topla| Pod1
    Prometheus -.->|/metrics topla| Pod2
    Grafana[Grafana] -->|sorgula| Prometheus
```

## CI/CD akışı

```mermaid
flowchart LR
    Dev[git push] --> GH[GitHub]
    GH --> Test[pytest]
    Test -->|geçti| Build[Docker build]
    Build --> Registry[ghcr.io]
    Test -.->|kaldı| Stop[merge engellenir]
```

## Bileşenler

- **Ingress:** Dış trafiği karşılar, doğru servise yönlendirir
- **Service:** İki uygulama pod'u arasında yük dağıtır
- **Deployment:** Pod'ların hep 2 kopya olmasını sağlar
- **PostgreSQL + PVC:** Kalıcı veri depolama
- **ConfigMap / Secret:** Yapılandırma ve parolalar
- **Prometheus + Grafana:** Metrik toplama ve görselleştirme
- **GitHub Actions:** Otomatik test ve imaj üretimi
