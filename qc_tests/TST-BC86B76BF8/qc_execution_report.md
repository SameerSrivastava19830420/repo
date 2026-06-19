# QC Scenario Execution Report

- Total scenarios: **4**
- Auto-executed: **0**  ·  Manual (deferred): **4**
- Passed: **0**  ·  Failed: **0**  ·  Errored: **0**  ·  Stub: **0**  ·  Skipped (signature): **0**

| Id | Kind | Status | Target | Notes |
|---|---|---|---|---|
| `QC-001` | manual_api | **manual_api** | `POST /api/loans` | references an HTTP endpoint — needs a live server, not executed in-process |
| `QC-002` | manual_api | **manual_api** | `GET /api/loans/{loanId}` | references an HTTP endpoint — needs a live server, not executed in-process |
| `QC-003` | manual_api | **manual_api** | `PATCH /api/loans/{loanId}/max-tenor` | references an HTTP endpoint — needs a live server, not executed in-process |
| `QC-004` | manual_api | **manual_api** | `PUT /api/loans/max-tenor` | references an HTTP endpoint — needs a live server, not executed in-process |

> Auto-executed scenarios were matched to callables in the generated bundle by name; manual ones require a human QA pass (or, for `manual_api`, a live server).
