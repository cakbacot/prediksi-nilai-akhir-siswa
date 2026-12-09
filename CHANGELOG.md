# Changelog

All notable changes to this project are documented in this file.

## [1.0.0] - 2026-12-09
### Added
- Finalized System Analyst documentation (`PRD.md`, `SRS.md`, `USE_CASE.md`, `ERD.md`, `API_SPEC.md`).
- Added Software Implementor artifacts: `Dockerfile` and `docs/DEPLOYMENT_GUIDE.md`.
- Added Quality Assurance artifacts: `docs/QA_TEST_PLAN.md` (`TC-01` to `TC-07`) and expanded `tests/test_api.py` (7 automated test cases).
- Added GitHub Actions CI pipeline (`.github/workflows/ci.yml`), `LICENSE`, `CHANGELOG.md`, and issue/PR templates.

### Changed
- Upgraded API and UI status to `v1.0.0` (Production Ready).

## [0.3.0] - 2026-12-09
### Added
- Exported Ridge Regression (`alpha=1`) into dual inference artifacts: `models/ridge_model.pkl` (`scikit-learn`) and `models/ridge_model.pth` (`PyTorch`).
- Implemented FastAPI REST backend (`POST /api/predict`, `GET /api/health`, `GET /api/metadata`).
- Built Vue.js 3 + Tailwind CSS single-page UI with 19 input features, 3 student presets, and engine switcher.
