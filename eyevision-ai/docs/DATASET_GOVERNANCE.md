# Dataset governance checklist

Dataset: `mujammil131/eyeDiseasDdetectionModel` (Hugging Face)

Before training or commercial deployment:

- [ ] Read the dataset card and linked source repository; obtain written clarity on license and commercial use.
- [ ] Establish image provenance, collection setting, consent/ethics approvals, de-identification and permitted purposes.
- [ ] Verify what each of the eight labels means, who assigned it, and whether labels represent image-level findings or patient diagnoses.
- [ ] Determine modality and acquisition protocol for every image; exclude mixed or unknown modalities from a modality-specific model.
- [ ] Identify patient/subject/site/device identifiers and create disjoint train, validation and test partitions at patient level (preferably site/device-disjoint external test too).
- [ ] Detect exact and near-duplicate images; audit leakage and source overlap.
- [ ] Assess class balance, image quality, demographic coverage and subgroup representation.
- [ ] Freeze dataset revision/checksum and preprocessing code; record lineage for every trained model.
- [ ] Have qualified ophthalmologists review label quality and adjudicate disagreements.

A single `train` split and image-level labels do not establish a valid clinical test set. Do not report model performance as clinical accuracy without a prospective, representative, independent study.
