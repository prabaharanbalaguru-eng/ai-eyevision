"""Download and audit the HF dataset metadata; images are not copied into the repo."""
import argparse, json, hashlib
from collections import Counter
from pathlib import Path
from datasets import load_dataset

DATASET_ID = "mujammil131/eyeDiseasDdetectionModel"

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--output', default='ml/artifacts/dataset_audit.json')
    p.add_argument('--revision', default='main')
    args = p.parse_args()
    ds = load_dataset(DATASET_ID, split='train', revision=args.revision)
    label_col = next((c for c in ('label', 'class', 'diagnosis', 'labels') if c in ds.column_names), None)
    image_col = next((c for c in ('image', 'img', 'image_path') if c in ds.column_names), None)
    counts = Counter(str(x) for x in ds[label_col]) if label_col else Counter()
    # Detect possible subject identifiers, but never assume their semantics without dataset documentation.
    id_candidates = [c for c in ds.column_names if any(k in c.lower() for k in ('patient', 'subject', 'person', 'case'))]
    report = {
      'dataset_id': DATASET_ID, 'revision_requested': args.revision,
      'rows': len(ds), 'columns': ds.column_names, 'label_column': label_col,
      'image_column': image_col, 'label_counts': dict(counts),
      'possible_subject_id_columns': id_candidates,
      'subject_level_split_available': bool(id_candidates),
      'license': ds.info.license, 'dataset_features': str(ds.features),
      'warnings': [
        'Verify license and commercial-use rights from the original source before use.',
        'Verify label definitions, collection protocol, consent, provenance, and image modality.',
        'No patient-level split is possible unless a verified subject identifier exists.',
        'Check near-duplicates and source overlap before model evaluation.'
      ]
    }
    out = Path(args.output); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, default=str))
    print(json.dumps(report, indent=2, default=str))

if __name__ == '__main__': main()
