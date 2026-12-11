# Architecture overview

```mermaid
flowchart LR
  Glasses[Wearable / imaging device] --> Adapter[Vendor SDK / Wi-Fi / USB adapter]
  Adapter --> Mobile[Flutter mobile client]
  Mobile --> API[FastAPI gateway]
  Web[Next.js clinician dashboard] --> API
  API --> DB[(PostgreSQL)]
  API --> Store[(Private image object storage)]
  API --> Queue[Async job queue - production extension]
  Queue --> Model[Modality-specific inference service]
  Model --> Review[Clinician review queue]
  Review --> DB
  HF[Hugging Face dataset] --> Audit[Dataset audit & lineage]
  Audit --> Train[Offline training/evaluation]
  Train --> Registry[Model registry - production extension]
  Registry --> Model
```

The API currently validates image file formats and deliberately abstains from screening. Add modality-specific quality and model services only after the dataset governance and clinical validation gates are complete.
