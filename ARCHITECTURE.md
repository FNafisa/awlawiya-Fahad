# Awlawiya | Architecture and Release Flow

**Workshop:** Software Engineering Practices for AI Systems  
**Project:** AI-Based Support Ticket Prioritization

## 1. Purpose and scope

Awlawiya is a small teaching service that proposes either `normal` or `high` priority for a synthetic support ticket. It uses a pre-fitted model and does not update real tickets, process personal data, or demonstrate production model accuracy.

The same API is preserved across the three workshop stages: API, container verification, and review/release.

## 2. Request flow

```text
Client sends ticket JSON
         |
         v
FastAPI  app/main.py
  - validate required fields and types
  - return HTTP 422 for invalid input
         |
         v
Prediction use case  app/domain.py
  - obtain a score through the model adapter
  - score >= 0.5 -> high; otherwise -> normal
         |
         v
Model adapter  app/model_adapter.py
  - load the versioned JSON artifact
  - calculate the score
         |
         v
API returns priority, score, and model_version
```

The request has three required fields: `hours_open` (0–720), `followups` (integer 0–30), and `service_interrupted` (boolean). Extra fields are rejected.

| Endpoint | Responsibility |
|---|---|
| `GET /health` | Confirm the application process responds, even without a usable model (200). |
| `GET /ready` | Confirm the model loaded (200); otherwise return 503. |
| `POST /v1/predict` | Return the prediction (200), reject invalid input (422), or report an unavailable model (503). |
| `GET /openapi.json` | Expose the machine-readable API contract. |

`app/settings.py` reads `MODEL_PATH`, normally pointing to `model/priority.json`. The model is loaded at application startup. Missing or malformed model files leave the service alive but not ready, preventing fabricated predictions. The version reported in results comes from the JSON model artifact (`synthetic-lr-v1`), not from the release tag.

## 3. Docker and Compose runtime

```text
GitHub Actions runner (host)
  http://127.0.0.1:8081
              |
              v
    Docker Compose network
     +-----------------------+
     | api                   |
     | Uvicorn :8000         |
     | app + model artifact  |
     +-----------------------+
              ^
              | http://api:8000
     +-----------------------+
     | smoke                 |
     | short-lived HTTP test |
     +-----------------------+
```

- `Dockerfile` uses `python:3.12-slim` and runs as non-root user `10001:10001`.
- The image is labeled `Awlawiya - AI-Based Support Ticket Prioritization` and uses `awlawiya:workshop` for the local Compose build.
- `compose.yaml` maps the host loopback port `127.0.0.1:8081` to container port `8000`. The internal smoke service continues to connect to `http://api:8000`.
- `.env.example` documents `API_PORT=8081`; it is not automatically loaded by Compose.
- The API healthcheck uses `scripts/smoke.py --ready-only`; the full smoke check runs after the API is healthy.

The actual Day 2 Compose and image-label verification passed in GitHub Actions:
https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49526541422

## 4. Source files and generated artifacts

The editable source is `notebooks/Awlawiya.ipynb` on `workshop/Fahad`, together with `.github/workflows/workshop.yml`, the README, this architecture note, and the materialization tool.

GitHub Actions executes `tools/materialize.py` to create the runnable `app/`, `model/`, `tests/`, `Dockerfile`, `compose.yaml`, and related files in the build directory. Those generated files belong in the `awlawiya-stage-<stage>` Actions artifact; they should not be copied manually to the repository root.

## 5. Verification and release flow

```text
Workshop notebook / project docs
             |
             v
Commit on workshop/Fahad -> GitHub Actions
             |
             v
Materialize -> Compile Python -> pytest
             |
             v
Ruff + mypy + human-review gate (Stage 3)
             |
             v
Docker Compose readiness + HTTP smoke checks
             |
             v
Reviewed PR -> merge into main -> green matching run
             |
             v
Create release tag v1.0.0 for verified commit
             |
             v
Publish checked image to GHCR
             |
             v
Fresh temporary staging job pulls exact image @sha256
             |
             v
HTTP checks -> record image digest and run evidence
```

The automated checks have distinct purposes: Python compilation checks syntax; pytest checks business rules, HTTP responses and model behavior; Ruff checks lint/format; mypy checks types; Compose checks the running service; staging validates the **published** image. A successful local test does not substitute for an actual Docker or staging run.

### Day 3 intentional regression evidence

- Expected red run: https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528601536 — commit `f107df0`, 1 failed / 13 passed. The `0.5` boundary was deliberately broken by using `score > 0.5`.
- Repaired run: https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528729652 — commit `3a6c36c`, 14 tests passed. Compilation, Ruff lint/format and mypy passed.
- The repaired Stage 3 workflow was still blocked by `Reviewer decision: pending`; this is **not** a completed review or a successful staging release.

**Pull request:** https://github.com/FNafisa/awlawiya-Fahad/pull/1

Do not merge until a real reviewer accepts the change and the final PR commit's checks are green. Do not create or move a release tag to bypass failing gates. Record the exact final main commit SHA and the separate GHCR `@sha256` image digest after publication.

## 6. Known limitation

The workshop's deterministic, synthetic test cases support repeatability and basic service verification. They do not establish predictive accuracy or fairness on live tickets, authentication, production throughput, or monitoring and model-drift readiness.
