# Metawork Kernel

Metawork projesi için FastAPI tabanlı CI/CD çekirdeği.

## Kurulum

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Çalıştırma

```bash
uvicorn app.main:app --reload
```

API dokümantasyonu: http://localhost:8000/docs

### Celery worker (CI/CD job çalıştırıcı)

```bash
celery -A app.workers.celery_app.celery_app worker --loglevel=info
```

## Test

```bash
pytest
```

## Klasör Yapısı

```
app/
├── main.py              # FastAPI giriş noktası
├── core/                # config, logging, güvenlik
├── api/v1/              # API sürüm 1
│   ├── router.py        # ana yönlendirici
│   └── endpoints/       # uç noktalar (health, pipelines)
├── models/              # SQLAlchemy ORM modelleri
├── schemas/             # Pydantic şemaları
├── services/            # iş mantığı katmanı
├── db/                  # veritabanı oturumu / engine
└── workers/             # Celery görevleri
tests/                   # testler
```
