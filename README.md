# QA Portfolio: Ramón Beltrán

[![QA Tests](https://github.com/ramon-beltran-qa/qa-portfolio-deck/actions/workflows/test.yml/badge.svg)](https://github.com/ramon-beltran-qa/qa-portfolio-deck/actions/workflows/test.yml)

**Junior QA Tester: manual, automation, API and performance testing, with AI-assisted workflows.**

One application under test, covered end to end: **Sauce Demo (Swag Labs)**, from test plan to
automated regression in CI, plus API and load testing on public demo services.

## At a glance

| Area | What is here |
|---|---|
| [Manual](01-manual/) | Test plan · 10 test cases · 5 bug reports · traceability matrix (18 requirements, 100% covered) |
| [UI automation](02-automation/) | 12 Playwright + pytest E2E tests, Page Object Model, HTML report, traces on failure |
| [API](02-automation/) | Postman collection, 5 CRUD requests / 14 assertions, run by Newman |
| [Performance](03-performance/) | k6 load test (10 VUs) with pass/fail thresholds |
| [CI/CD](.github/workflows/test.yml) | GitHub Actions: 3 parallel jobs on every push, reports as artifacts |
| [AI-assisted](05-ai-assisted/) | Cline agent + Playwright MCP on a local LLM, rules, workflows, audit hooks |

## Highlights
- **Bugs found:** 5, including possible XSS in checkout (BUG-03) and cart kept after logout (BUG-05).
  BUG-02 and BUG-05 have automated reproductions that will fail the day they are fixed.
- **Requirement → test → defect** traceability in [one matrix](01-manual/TRACEABILITY-MATRIX.md).
- **Every push is verified:** a red CI run means something broke.

## Run it locally
```bash
# E2E
cd 02-automation/playwright && pip install -r requirements.txt && python -m playwright install chromium && pytest -v
# API
newman run 02-automation/postman/collection.json -e 02-automation/postman/environment.json
# Performance
k6 run 03-performance/k6-scripts/quickpizza-load-test.js
```

## Stack
Playwright · pytest · Python · Postman/Newman · k6 · GitHub Actions · Cline · MCP

---
*Bug reports are written in Spanish (titles translated in [01-manual](01-manual/)). Last update: 2026-12-14.*
