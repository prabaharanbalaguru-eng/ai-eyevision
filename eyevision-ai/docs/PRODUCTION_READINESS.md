# Production readiness gates

This codebase is a starter implementation, not a production-certified medical system.

## Engineering gates
- Replace demo/no-op persistence with reviewed database migrations and tenant-scoped authorization on every query.
- Add OIDC/SSO, MFA, short-lived access tokens, refresh rotation, password recovery and role-based access control.
- Store images in private object storage with envelope encryption/KMS, signed short-lived URLs, retention/deletion workflows and malware scanning.
- Add rate limiting, WAF, secrets management, secure headers, CSP, dependency scanning, SBOM, SAST/DAST and penetration testing.
- Add structured logs with PHI redaction, metrics, tracing, alerting, backups, restore drills and disaster recovery.
- Add integration, load, contract, tenant-isolation and security tests; configure CI and protected main branch.
- Add data retention, export, deletion, consent withdrawal and immutable audit policies.

## Medical/AI gates
- Establish intended use and modality-specific device requirements.
- Verify dataset rights, provenance, consent, label quality and representativeness.
- Train and validate separate models for anterior-segment, fundus and OCT images; do not mix modalities by default.
- Use patient-level and external site/device validation; publish confidence intervals, sensitivity, specificity, PPV/NPV, AUROC/AUPRC, calibration, ungradable rate and subgroup performance.
- Set clinically justified abstention thresholds and monitor drift; never convert low confidence into a reassuring normal result.
- Conduct prospective clinical validation and clinician usability/human-factors studies.
- Obtain India-specific regulatory, privacy and legal assessment before any clinical deployment or claims.

## Hardware integration
Bluetooth Low Energy is commonly suitable for pairing/control/telemetry but may not expose raw camera frames. Confirm the exact eyewear vendor SDK, image-transfer mechanism, permissions, supported firmware and commercial distribution terms. Do not assume a Bluetooth connection provides live camera access. A macro/slit-lamp adapter, fundus camera and OCT are distinct hardware paths.
