# EyeVision AI — GitHub-ready starter

A modular, research-first eye-image screening platform. This repository integrates the Hugging Face dataset `mujammil131/eyeDiseasDdetectionModel` through a reproducible ingestion and audit pipeline. **It is not a medical device and does not diagnose disease.** Predictions are research-only until dataset rights, clinical validity, intended-use requirements, regulatory obligations, and independent prospective validation are established.

## Architecture

- `backend/`: FastAPI API, SQLAlchemy persistence, screening workflow, consent/audit primitives.
- `ml/`: Hugging Face dataset audit/download, preprocessing, patient-group split where identifiers exist, PyTorch training/evaluation.
- `frontend/`: Next.js dashboard shell.
- `infra/`: Docker Compose for local development.
- `docs/`: dataset governance, safety, deployment notes.

## Dataset

Source: https://huggingface.co/datasets/mujammil131/eyeDiseasDdetectionModel

The public dataset page currently shows one `train` split, 6,392 rows, 512×512 image previews, and eight classes. Its dataset card indicates that more information is needed. Do not infer patient-level independence, clinical representativeness, or commercial licensing from these facts. Review the source card and repository files before use. The ingestion script records the dataset revision and label counts and creates an audit report. It intentionally does not publish dataset images into this repository.

## Quick start

```bash
cp .env.example .env
docker compose -f infra/docker-compose.yml up --build
```

API: http://localhost:8000/docs  
Web: http://localhost:3000

## Dataset audit and training

Use Python 3.11+ in a separate ML environment (GPU recommended for training):

```bash
python -m venv .venv
source .venv/bin/activate                 # Windows: .venv\Scripts\activate
pip install -r ml/requirements.txt
python ml/audit_dataset.py --output ml/artifacts/dataset_audit.json
```

Inspect `dataset_audit.json` and verify the dataset's licensing, provenance, label semantics, image modality, duplicate rate, and subject identifiers before training. Training is deliberately blocked unless `--i-have-reviewed-dataset-rights` is supplied:

```bash
python ml/train.py --output-dir ml/artifacts/model --i-have-reviewed-dataset-rights
```

If patient/subject identifiers are absent, the script uses a stratified image-level split and explicitly marks the result as potentially leakage-prone. Do not treat such metrics as clinical performance. Replace this split with a subject-level split before any clinical claims.

## API examples

```bash
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/dataset/status
```

The screening endpoint returns an abstention/research-only response by default. To enable local experimental inference after training, set `EYE_MODEL_PATH` to the exported model directory. It still does not provide a diagnosis or treatment recommendation.

## Before production deployment

This starter is not a completed or certified production medical system. Complete the controls in `docs/PRODUCTION_READINESS.md`: managed object storage, encryption/KMS, MFA, refresh-token rotation, tenant isolation tests, threat modelling, DPIA/privacy review, immutable audit retention, monitoring, backups, disaster recovery, device/vendor SDK validation, clinical validation, and India-specific regulatory/legal review.

## Mobile starter

`mobile/` contains a Flutter capture-companion shell and dependencies for image capture, BLE discovery, and secure local storage. Vendor-specific eyewear camera access is intentionally not implemented: confirm the manufacturer's SDK and image-transfer support before writing an adapter. BLE pairing by itself does not imply access to the glasses camera stream.
