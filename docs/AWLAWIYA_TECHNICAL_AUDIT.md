# Awlawiya | Technical Assessment and Submission Audit

**Project:** AI-Based Support Ticket Prioritization  
**Student:** Fahad Alnafisa  
**Training program:** SDAIA Academy — Software Engineering Practices for AI Systems  
**Source branch:** `workshop/Fahad`  
**Notebook:** `notebooks/Awlawiya.ipynb` (`STAGE = 3`)  
**Audit date:** 15 December 2026

## Assessment basis and limitations

I reviewed the instructor-provided `Awlawiya student self-check` script, the generated project source inside the notebook, the GitHub workflow and the available Actions logs.

The instructor script defines **nine local criteria (A1, A2, A3, D1, D2, T1, T2, T3, Q1)** worth five points each (45 local points), **seven external evidence criteria (D3, C1, C2, C3, C4, S1, S2)** worth five points each (35 external points), and states that it does **not** assess the 20 administrative points or award an official grade.

**Important:** This document is an evidence audit, **not the output of executing the instructor's end-to-end self-check script**. The additional adversarial checks in that script have not been separately run here. Static checks and workshop CI evidence are reported accurately below, without converting them into an official numeric score.

## Local technical criteria — code inspection and recorded CI

| ID | Requirement | Inspected evidence | Current assessment |
|---|---|---|---|
| A1 | OpenAPI contract and response fields | `app/main.py`; routes `/health`, `/ready`, `/v1/predict`; response fields `priority`, `score`, `model_version` | Implemented; original API tests pass |
| A2 | Valid 200 / invalid 422 | Strict Pydantic field constraints and `tests/test_api.py` | Implemented; tests pass |
| A3 | Missing / corrupt model 503, health remains 200 | `MODEL_PATH` and startup handling; degraded-model tests | Implemented; tests pass |
| D1 | Non-root Docker user and OCI image title | `USER 10001:10001`, nonempty `org.opencontainers.image.title` | Verified by Day 2 Actions |
| D2 | Compose host 8081 / internal 8000 and service readiness | `compose.yaml`, `.env.example`, `service_healthy` | Verified by Day 2 Actions |
| T1 | Threshold exactly 0.5 returns high | `tests/test_core.py` and D3.A deliberate regression | Explicit red/repair evidence |
| T2 | Extra student 422 test | Fractional follow-up input in `tests/test_api.py` | Implemented; API tests pass |
| T3 | Fixed model behavior and missing/empty/corrupt model | `tests/test_behavior.py` | Implemented; model tests pass |
| Q1 | Ruff lint/format and mypy | `pyproject.toml` and Stage 3 Actions | All checks passed before review gate |

**Stage 3 CI evidence:** [Latest README-update verification run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49530719506). Python compilation and `Install and test` passed. The Stage 3 quality-gate job remains red because `Reviewer decision: pending` is deliberately present. This is a required external review dependency, not a new test regression.

## External evidence requirements

| ID | Evidence | Actual status |
|---|---|---|
| D3 | Real Docker and Compose checks | **Verified** in [Day 2 successful run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49526541422), including HTTP and host-port/image-label checks |
| C1 | Compile check on matching commit | **Verified** in [D3.A compile run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528332480) |
| C2 | Intentional red then repaired tests | **Verified:** [red 13 passed / 1 failed](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528601536) → [14 tests passed after repair](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528729652) |
| C3 | Merged verified source, release tag and publication | **Pending:** real peer/instructor approval and final green PR checks |
| C4 | Published `@sha256` verified in temporary staging | **Not executed:** no published release yet |
| S1 | Architecture and separation of responsibilities | **Documented:** [ARCHITECTURE.md](../ARCHITECTURE.md) |
| S2 | Model path, version, readiness and release flow | **Documented:** [ARCHITECTURE.md](../ARCHITECTURE.md) and `app/settings.py` |

The workshop workflow already includes the GHCR publishing and fresh temporary staging jobs. They are expected to run when a valid version tag points to a verified, reviewed commit in `main`.

## Human review — required gate

- [Pull Request #1](https://github.com/FNafisa/awlawiya-Fahad/pull/1) is open, with an explicit request for peer/instructor feedback.
- At this audit point, **no genuine PR review has been submitted**.
- An attempt to request the instructor account `almiyead-rgb` as a GitHub reviewer was rejected because it is not a repository collaborator. The instructor can still review the public PR via the browser or be granted access by the repository owner where appropriate.
- `REVIEW.md` continues to show `Reviewer decision: pending`; it must not be changed to `accept` until genuine feedback and acceptance are received and recorded.
- Do not merge or publish a release to bypass this requirement.

## Administrative submission requirements

The instructor requested the final submission via **private message**, containing the GitHub repository URL, full **three-part Arabic name**, and **email address to receive the certificate**. Team member names are required only for a team; this is an individual submission.

Do **not** put the certificate email or a personal phone number in a public GitHub README. Submit that information privately to the instructor.

The complete workshop handoff should also contain the reviewed PR, red and repaired run URLs, successful Compose evidence, final merged notebook and commit SHA, release tag, exact registry image digest, successful staging HTTP run, and Stage 3 artifact link once these exist.

## Engineering decision and limitation

**Decision:** I kept the priority threshold outside the HTTP route. The `test_threshold_boundary` test caught a deliberate single-character regression at score `0.5`, giving direct evidence that automated regression tests protect the intended rule.

**Limitation:** Fixed synthetic examples and passing CI checks do not establish accuracy, fairness, model-drift monitoring, capacity, or authentication/security suitability for operating a real support queue.
