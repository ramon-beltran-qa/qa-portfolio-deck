# Module 3: Performance testing (k6)

Load test for **[QuickPizza](https://quickpizza.grafana.com)**, the public demo app that Grafana
provides for practising k6 (testing third-party production sites without permission is not done here).

## Scenario ([`quickpizza-load-test.js`](k6-scripts/quickpizza-load-test.js))
- Ramp 0 → 10 virtual users in 10 s, hold 20 s, ramp down 5 s
- Each iteration: home page → `GET /api/quotes` → `POST /api/pizza` (recommendation)

## Acceptance criteria (k6 thresholds)

| Metric | Threshold |
|---|---|
| `http_req_failed` | < 1% |
| `http_req_duration` p95, all requests | < 1500 ms |
| `http_req_duration` p95, recommendation | < 2000 ms |
| `checks` | > 99% |

If any threshold fails, k6 exits with an error and the CI job turns red.

## Run
```bash
k6 run 03-performance/k6-scripts/quickpizza-load-test.js
```
Results: the `performance` job of each [GitHub Actions run](https://github.com/ramon-beltran-qa/qa-portfolio-deck/actions); the full summary is
attached as the `k6-summary` artifact (`k6-summary.json`).
