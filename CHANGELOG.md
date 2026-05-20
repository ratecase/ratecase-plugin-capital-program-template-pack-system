# Changelog

All notable changes to `ratecase-plugin-capital-program-template-pack-system`
will be documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-05-19

### Added
- Initial release (prompt p5-00).
- Five system Capital Program templates:
  - `wildfire-mitigation` — Wildfire Mitigation Program (5 starter projects)
  - `ami-smart-meter` — AMI Smart Meter Deployment (3 starter projects)
  - `cyber-endpoint` — Cybersecurity Endpoint Hardening (2 starter projects)
  - `pole-replacement` — Pole Replacement Recurring (1 starter project, KPI defaults)
  - `it-modernization` — IT Systems Modernization (4 starter projects)
- `CapitalProgramTemplatePackPlugin` extending `RateCasePlugin`.
- `CapitalProgramTemplate` / `DefaultCapitalProject` / `Alternative` pydantic
  schemas in `schemas.py`.
- YAML-as-source-of-truth template format under
  `src/.../templates/*.yaml`. Loader validates each file against the
  pydantic schema at import time so a malformed template fails fast.
