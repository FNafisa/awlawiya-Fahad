# Awlawiya | AI-Based Support Ticket Prioritization

## Branch submission handoff

**This repository is submitted from [`workshop/Fahad`](https://github.com/FNafisa/awlawiya-Fahad/tree/workshop/Fahad), not the unmerged `main` branch.** Start with [FAHAD_SUBMISSION.md](FAHAD_SUBMISSION.md) for the full evidence and submission checklist.

**D3 verification evidence:** The [latest matching workshop run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49534524955) verified Python compilation, 14 automated tests, Docker Compose HTTP checks and the Stage 3 artifact. The [instructor's actual technical self-check](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49534524778) passed **45/45 locally assessable points**, with the assessment report available as a separate [GitHub Actions artifact](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49534524778/artifacts/16875747908). External review and tagged release checks are outside this local score.


**Prepared by:** Fahad Alnafisa  
**Workshop:** Software Engineering Practices for AI Systems  
**Program:** SDAIA Academy

![SDAIA](https://img.shields.io/badge/Program-SDAIA%20Academy-1d7764) ![Python](https://img.shields.io/badge/Python-3.12-blue) ![Workshop](https://img.shields.io/badge/Project-Awlawiya-3156a5)

**Topics:** `SDAIA` · `AI Software Engineering` · `FastAPI` · `Docker Compose` · `CI/CD` · `GitHub Actions`  
**Submission type:** Individual project (not a team)

## What this service does

Awlawiya is a simple AI-based service that helps support teams
determine the priority of incoming tickets based on three inputs:

- The number of hours a ticket has been open.
- The number of follow-ups received.
- Whether the service has been interrupted.

Based on these inputs, the model suggests whether the ticket
should be assigned a normal or high priority, along with a score
and the model version used for the prediction.

The service uses synthetic data for demonstration purposes and
does not interact with or make changes to real support tickets.

The main objective of this exercise is to understand how software
engineering practices can be applied to AI systems, starting from
an existing model and gradually developing it into a testable,
reproducible and deployable service.

## Workshop Progress

| Day | Topic | Status |
|-----|-------|--------|
| Day 1 | From a Model to an API Service | ✅ Completed |
| Day 2 | Docker and Docker Compose | ✅ Completed |
| Day 3A | Compile gate and intentional threshold regression | ✅ Completed with red/repair evidence |
| Day 3B | Static quality, assessment and review | ✅ Technical checks and 45/45 local assessment; human reviewer acceptance not yet recorded |
| Day 3C | Tag, GHCR publication and digest-verified staging | ⏳ Not executed; requires genuine review, verified merge and release |

## Repository structure

The notebook is the single editable source of the application and tests. GitHub Actions materializes the executable files as a run artifact; I do not duplicate those generated project files at repository root.

```text
awlawiya-Fahad/
├── notebooks/
│   └── Awlawiya.ipynb             # My Day 1–3 implementation and student notes
├── .github/
│   └── workflows/
│       └── workshop.yml           # Compile, test, Compose and release pipeline
├── tools/
│   └── materialize.py             # Generates runnable project from marked cells
├── README.md                      # Project summary and reproducibility
├── ARCHITECTURE.md                # Runtime and release diagrams
├── RUBRIC.md                      # Workshop evidence criteria (reference)
├── SUBMISSION.md                  # Workshop submission instructions (reference)
├── docs/                          # Workshop reference material
├── reference/                     # Starter/reference materials
└── templates/                     # Workshop templates

GitHub Actions artifact: awlawiya-stage-3/
├── app/                            # FastAPI, rule, adapter, settings
├── model/priority.json             # Pre-fitted synthetic model
├── tests/                          # Unit, API and model behavior tests
├── scripts/smoke.py                # Runtime HTTP verification
├── Dockerfile
├── compose.yaml
├── .env.example
├── .dockerignore
├── pyproject.toml
└── REVIEW.md                       # Real review evidence / pending state
```

The generated `awlawiya-stage-3` artifact is produced only when the corresponding GitHub Actions job reaches the artifact-upload step.

## How to Reproduce

### Day 1 – Google Colab

1. Open the [Awlawiya Notebook](https://github.com/FNafisa/awlawiya-Fahad/blob/workshop/Fahad/notebooks/Awlawiya.ipynb) in Google Colab.
2. Set `STAGE = 1`.
3. Run the setup cells and the Day 1 sections sequentially.
4. Run the automated tests and review the API responses in D1.C.

### Day 2 – Docker and Docker Compose

1. Continue using the same Awlawiya notebook.
2. Run the setup and completed Day 1 sections if the runtime has been reset.
3. Run the Day 2 project file cells sequentially.
4. Execute the automated behavior tests in D2.C.
5. Set `STAGE = 2` and commit the notebook to GitHub.
6. Open the corresponding GitHub Actions workflow to verify the Docker image build, container readiness and HTTP smoke tests.

The successful execution can be reviewed through the following links:

- [Day 2 – Successful GitHub Actions Run #22](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384)
- [Day 2 – Verification Logs](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384/job/152474040003)
- [Day 2 – Download Project Artifact](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384/artifacts/16869854791)

### Running Docker Compose Locally

With Docker Compose available, download and extract the
`awlawiya-stage-2` artifact from the successful GitHub Actions
run and execute the following commands from its directory.

```sh
docker compose up --build --wait api
docker compose run --rm --no-deps smoke
docker compose down -v
```

The API is accessible locally at the following address while
the container is running:

```text
http://127.0.0.1:8081
```

The interactive API documentation is available at:

```text
http://127.0.0.1:8081/docs
```

Docker execution was verified through GitHub Actions.
Local Docker execution has not been independently verified.

### Day 3 — Final Reproduction

Day 3A's controlled regression is complete and documented below. The threshold has been restored, and the Stage 3 workflow has passed **14 automated tests**, Python compilation, Docker Compose, image-label/port verification, Ruff lint/format and mypy. A downloadable **Stage 3 project artifact has been generated**. The instructor's standalone assessment also achieved **45/45 locally assessed technical points**. The overall release workflow still requires actual human-review acceptance before merging and publishing; there is no verified image digest or staging release.

Once a real reviewer accepts PR #1, the completion path is:
1. Record the reviewer's specific comment, my response and actual acceptance in the notebook's `REVIEW.md` cell.
2. Confirm the matching final PR commit passes every GitHub Actions check, including Docker Compose smoke and the image-label/port check.
3. Merge the reviewed PR into `main`, then verify the matching commit's own workflow.
4. Create a new release tag (such as `v1.0.0`) pointing to that verified `main` commit.
5. Check that the publish job pushes the image to GitHub Container Registry and the fresh staging job verifies the exact `@sha256` image digest over HTTP.
6. Download and retain the `awlawiya-stage-3` artifact and record the run, release and digest evidence.

**Current release status: not yet published.** The synthetic workshop application is not a permanently hosted production service.


## API Contract

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Checks whether the application is running. |
| GET | `/ready` | Checks whether the model is loaded and ready. Returns 503 if unavailable. |
| POST | `/v1/predict` | Validates the ticket details and returns a priority prediction. |

### Input Requirements

| Input | Data Type | Accepted Values |
|-------|-----------|-----------------|
| `hours_open` | Float | 0 to 720 hours |
| `followups` | Integer | 0 to 30 |
| `service_interrupted` | Boolean | True or False |

### Example Request

```json
{
  "hours_open": 2,
  "followups": 0,
  "service_interrupted": false
}
```

### Observed Response

The following response was obtained during the Day 1 testing
exercise in Google Colab.

**HTTP Status Code — 200 OK**

```json
{
  "priority": "normal",
  "score": 0.004084,
  "model_version": "synthetic-lr-v1"
}
```

The model classified the ticket as normal priority.
The returned score is a model output and should not be
interpreted as a calibrated confidence level.

### HTTP Response Codes

| Status Code | Meaning |
|-------------|---------|
| 200 | The request was processed successfully. |
| 404 | The requested endpoint does not exist. |
| 422 | The request contains invalid input. |
| 503 | The model is unavailable or not ready to serve predictions. |

## Testing and Verification

### Day 1 – API Testing

Before running the tests, I expected the API to reject both
string and fractional values for the number of follow-ups,
since follow-ups represent discrete events that should be
counted as whole numbers.

To verify this assumption, I added an additional negative test
case using 0.5 as the number of follow-ups.

All 8 tests passed successfully in 0.34 seconds in Google Colab.

| Scenario | Expected Result | Observed Result | Status |
|----------|-----------------|-----------------|--------|
| Valid ticket | 200 | 200 | ✅ Passed |
| String value for follow-ups | 422 | 422 | ✅ Passed |
| Fractional follow-up count | 422 | 422 | ✅ Passed |
| Unavailable model readiness | 503 | 503 | ✅ Passed |
| Application health with unavailable model | 200 | 200 | ✅ Passed |

What I found interesting during this exercise is that the
application remained operational even when the model was
unavailable. This helped me understand the importance of
distinguishing between application health and model readiness.

#### GitHub Actions

The Day 1 implementation was also successfully verified
through GitHub Actions.

- [Day 1 – Successful GitHub Actions Run #16](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49505120443)
- [Day 1 – Verified Commit](https://github.com/FNafisa/awlawiya-Fahad/commit/0342605f254b0f364dc7358707fbce640a33e787)

### Day 2 – Docker and Docker Compose

During this exercise, I packaged the AI service developed on
Day 1 using Docker and configured Docker Compose to manage
the API and smoke test services.

I added a descriptive title to the Docker image and reviewed
how the application, model and dependencies are included
during the image build process.

I also changed the host port from 8000 to 8081 while maintaining
the internal container port at 8000.

What I found interesting is that we can change how we access
the application externally without having to change the
internal communication between the services.

#### Docker Configuration

| Configuration | Value |
|---------------|-------|
| Base Image | `python:3.12-slim` |
| Working Directory | `/service` |
| Image Tag | `awlawiya:workshop` |
| Image Title | Awlawiya - AI-Based Support Ticket Prioritization |
| Runtime User | `10001:10001` |
| Host Address | `127.0.0.1:8081` |
| Internal Container Port | `8000` |
| Model Path | `/service/model/priority.json` |
| Health Check Endpoint | `/ready` |
| Health Check Interval | 2 seconds |
| Health Check Timeout | 3 seconds |
| Health Check Retries | 20 |

#### Docker Compose Services

| Service | Responsibility |
|---------|----------------|
| `api` | Runs the AI service and handles prediction requests. |
| `smoke` | Performs HTTP checks to verify the behavior of the running service. |

The smoke test service depends on the API service being healthy.
This ensures that the verification process starts once the
application is ready to serve predictions.

#### Model Behavior Testing

I introduced an additional test case to simulate a situation
where the model file exists but contains no data, which could
happen, for example, if a file transfer was interrupted.

All 14 automated tests passed successfully in 0.56 seconds
in Google Colab, including the additional test cases introduced
throughout Day 1 and Day 2.

| Scenario | Expected Behavior | Status |
|----------|-------------------|--------|
| Normal priority ticket | Classified as normal | ✅ Passed |
| High priority ticket | Classified as high | ✅ Passed |
| Score comparison | High-priority ticket receives a higher score | ✅ Passed |
| Repeated prediction | Consistent prediction for the same input | ✅ Passed |
| Missing model file | Application remains alive and reports model unavailability | ✅ Passed |
| Empty model file | Application remains alive and reports model unavailability | ✅ Passed |
| Corrupted model file | Application remains alive and reports model unavailability | ✅ Passed |
| Model version verification | Correct model version is returned | ✅ Passed |

#### Controlled Failure and Recovery

To better understand how Docker Compose handles service
readiness, I intentionally changed the readiness endpoint
in the smoke test script from `/ready` to `/does-not-exist`.

I expected the application to start normally while the
readiness check failed due to the incorrect endpoint.

What I found particularly interesting is that all 14 automated
tests passed, the Docker image was built successfully and
the application started normally. However, the overall
workflow failed.

After investigating the execution logs, I identified repeated
HTTP 404 responses because the specified endpoint did not exist.

Consequently, Docker marked the container as unhealthy and
prevented the full smoke test from proceeding.

The following messages were observed in the failed workflow.

```text
14 passed in 0.44s

Application startup complete.

GET /does-not-exist HTTP/1.1" 404 Not Found

container build-api-1 is unhealthy
```

I restored the original readiness endpoint to `/ready` and
committed the correction. The subsequent workflow completed
successfully without requiring any changes to the application
or prediction logic.

#### Failure and Recovery Comparison

| Verification | Run #21 – Intentional Failure | Run #22 – Recovery |
|--------------|-------------------------------|--------------------|
| Python Tests | ✅ 14 passed | ✅ 14 passed |
| Docker Image Build | ✅ Passed | ✅ Passed |
| Application Startup | ✅ Passed | ✅ Passed |
| Readiness Endpoint | `/does-not-exist` | `/ready` |
| Container Health | ❌ Unhealthy | ✅ Healthy |
| Full HTTP Smoke Test | Blocked | ✅ Passed |
| Overall Workflow | ❌ Failed | ✅ Passed |

- [Intentional Failure – Run #21](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49523867873)
- [Failure Investigation Logs](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49523867873/job/152470193201)
- [Successful Recovery – Run #22](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384)
- [Successful Recovery Logs](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384/job/152474040003)

#### Docker and HTTP Smoke Test Results

The following results were obtained from the successful
GitHub Actions execution after correcting the readiness
endpoint.

```text
14 passed in 0.46s

Container build-api-1 Healthy

PASS prediction=normal model=synthetic-lr-v1
PASS prediction=high model=synthetic-lr-v1
PASS invalid request=422
PASS host address=127.0.0.1:8081
PASS OCI title=Awlawiya - AI-Based Support Ticket Prioritization
```

| Verification | Observed Result | Status |
|--------------|-----------------|--------|
| Automated Tests | 14 passed in 0.46 seconds | ✅ Passed |
| Normal Ticket Prediction | normal | ✅ Passed |
| High Priority Ticket Prediction | high | ✅ Passed |
| Invalid Request | HTTP 422 | ✅ Passed |
| Model Version | synthetic-lr-v1 | ✅ Passed |
| Container Health | Healthy | ✅ Passed |
| Host Address | 127.0.0.1:8081 | ✅ Passed |
| Image Title | Awlawiya - AI-Based Support Ticket Prioritization | ✅ Passed |
| Stage 2 Artifact | Successfully generated | ✅ Passed |

#### Key Takeaway

One of the main takeaways for me from this exercise is that
having a working application and passing all automated tests
does not necessarily guarantee a successful deployment.

The configuration, dependencies and communication between
services are equally important and need to be verified
as part of the deployment process.

I also found the controlled failure exercise particularly
useful because it allowed me to observe the impact of a
configuration change, investigate the execution logs,
identify the cause of the failure and verify the correction.

## Day 3 — CI/CD, Review and Release Evidence

### D3.A — Deliberate failure and repair

| Evidence | Result | Link |
|---|---|---|
| Python compile step | Passed before `Install and test` | [Workflow run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528332480) |
| Deliberate threshold regression | Expected red: **13 passed, 1 failed** at 0.5 | [Run and commit](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528601536) |
| Restored `score >= 0.5` | **14 passed**, Ruff and mypy passed | [Repair run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528729652) |
| Day 2 Compose acceptance | Image build, real HTTP smoke, `127.0.0.1:8081` and OCI title passed | [Verified Compose run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49526541422) |

The repaired Stage 3 run's **overall** result is not green because the human-review gate explicitly checks for `Reviewer decision: accept`, which is still pending. The test results above are not substitutes for that approval.

### D3.B — Review and static quality

- [Pull Request #1](https://github.com/FNafisa/awlawiya-Fahad/pull/1): open for instructor/peer review, **not merged**.
- `REVIEW.md` is generated by the notebook and records the failure, repair, test links and production limitations.
- A real review comment, my response and explicit acceptance are still required. I have not self-approved the PR.
- All 14 pytest cases, Ruff lint, Ruff formatting and mypy passed in the repaired workflow, prior to the pending review gate.

### D3.C — Image publication

**Not yet verified.** No `v1.0.0` release, GHCR image digest or temporary staging result is claimed. The workflow already contains separate publish and staging jobs, which should only run after a verified review, merge and new release tag.

See [ARCHITECTURE.md](ARCHITECTURE.md) for the HTTP and release architecture, [Technical Assessment and Submission Audit](docs/AWLAWIYA_TECHNICAL_AUDIT.md) for the instructor-criteria evidence matrix, and [Pull Request #1](https://github.com/FNafisa/awlawiya-Fahad/pull/1) for current review status.

## Architecture and Evidence

### Separation of Responsibilities

One of the design decisions that I appreciated during this
exercise is the separation of responsibilities between the
API, prediction logic, model loading and configuration.

For example, changing the location of the AI model only
requires updating the `MODEL_PATH` environment variable,
without having to modify the API routes or prediction logic.

This makes the application easier to maintain and allows
changes to be introduced independently.

| Component | Responsibility |
|-----------|----------------|
| `app/main.py` | API endpoints, request validation and application lifecycle |
| `app/domain.py` | Prediction logic and priority classification |
| `app/model_adapter.py` | Model loading and scoring |
| `app/settings.py` | Application configuration and model location |
| `model/priority.json` | Pre-fitted model parameters |
| `Dockerfile` | Application packaging and runtime configuration |
| `compose.yaml` | Service coordination, networking and dependency management |
| `scripts/smoke.py` | HTTP readiness and service behavior verification |
| `tests/` | Automated testing and behavior verification |

### Containerization Decisions

During Day 2, I identified several design decisions that
contribute to the maintainability and reliability of the
service.

- Packaging the existing application and model together
  helps maintain a consistent execution environment.
- Running the application under a non-root user limits
  unnecessary privileges.
- Binding the published port to localhost limits direct
  access to the host machine.
- Separating the host port from the container port provides
  flexibility in deployment configuration.
- Using model readiness as a dependency helps prevent
  premature execution of subsequent service checks.
- Performing HTTP smoke tests provides additional confidence
  that the packaged application behaves as expected.

### Limitations

The current implementation uses a pre-fitted model based
on synthetic data.

Although the automated tests confirm that the application
behaves as expected for the tested scenarios, they do not
measure the model's accuracy or its ability to generalize
to real-world support tickets.

The current verification also focuses on functional behavior,
container readiness and deployment configuration.

Additional areas such as load testing, scalability, model
performance monitoring, data drift and production security
would require further assessment before considering a
real-world deployment.

### Project Evidence

#### Day 1 – Model API

| Evidence | Reference |
|----------|-----------|
| API Contract Review | [102862b](https://github.com/FNafisa/awlawiya-Fahad/commit/102862b7f90787acc5db59c4e196681da5a2852c) |
| Separation of Responsibilities | [c2c31db](https://github.com/FNafisa/awlawiya-Fahad/commit/c2c31dbea6e7e7f32c2c47a91735702d050015ca) |
| Testing and Verification | [0342605](https://github.com/FNafisa/awlawiya-Fahad/commit/0342605f254b0f364dc7358707fbce640a33e787) |
| Successful CI Run | [Run #16](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49505120443) |
| Day 1 Documentation | [e560a46](https://github.com/FNafisa/awlawiya-Fahad/commit/e560a462847dddbc9b26b109df353aec7d9f8659) |

#### Day 2 – Docker and Docker Compose

| Evidence | Reference |
|----------|-----------|
| Docker Image Configuration | [9685201](https://github.com/FNafisa/awlawiya-Fahad/commit/9685201a2ab1d4ea370a44b8020e757f1e0d3732) |
| Docker Compose Configuration | [2216537](https://github.com/FNafisa/awlawiya-Fahad/commit/2216537fe4e704f65532b29bbb073ea044296efe) |
| Model Behavior Testing | [a5971cc](https://github.com/FNafisa/awlawiya-Fahad/commit/a5971cc68d28c8e85c9a9277b6fbf76713b973ef) |
| Intentional Failure Commit | [8cf7667](https://github.com/FNafisa/awlawiya-Fahad/commit/8cf766727af1da1ad6d682991bfcffb42a36717f) |
| Controlled Readiness Failure | [Run #21](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49523867873) |
| Readiness Correction Commit | [94a4df4](https://github.com/FNafisa/awlawiya-Fahad/commit/94a4df4f4babf7308e852b8012879c8315ad31b9) |
| Successful Recovery | [Run #22](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384) |
| Docker Compose Verification | [Passed](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384/job/152474040003) |
| HTTP Smoke Test | [Passed](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384/job/152474040003) |
| Live Host Port and Image Title | [Verified](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384/job/152474040003) |
| Stage 2 Artifact | [Download](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49524974384/artifacts/16869854791) |

#### Day 3 – CI/CD, Code Review and Release

| Evidence | Reference |
|----------|-----------|
| Architecture Documentation | [ARCHITECTURE.md](ARCHITECTURE.md) |
| Reviewed Pull Request | [PR #1 — awaiting real review](https://github.com/FNafisa/awlawiya-Fahad/pull/1) |
| Failed Regression Test | [Expected red run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528601536) |
| Repaired Regression Test | [14 tests and static checks passed; reviewer gate pending](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528729652) |
| Stage 3 build and Docker HTTP verification | [Verified compile, tests, Compose, port, and artifact](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49534524955); review gate not accepted |
| Instructor technical self-check | [45/45 locally assessed points](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49534524778); excludes separate external and administrative criteria |
| Stage 3 downloadable project artifact | [Available in the verified GitHub Actions run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49534524955) |
| Final student notebook (submission branch) | [notebooks/Awlawiya.ipynb](notebooks/Awlawiya.ipynb) |
| Human peer/instructor review | [PR #1](https://github.com/FNafisa/awlawiya-Fahad/pull/1) — no independent acceptance recorded |
| Tagged release and GHCR digest | Not produced; blocked by human review / merge |
| Digest-pinned staging verification | Not run; requires a published GHCR image |
| Submission branch and commit history | [workshop/Fahad](https://github.com/FNafisa/awlawiya-Fahad/tree/workshop/Fahad) |


## Training-program attribution

Awlawiya was developed as my **individual student project** for the three-day **Software Engineering Practices for AI Systems** training workshop under **SDAIA Academy** (December 2026).

The training's [Awlawiya workshop repository](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop) supplied the initial teaching notebook, synthetic pre-fitted model, lab sequence, assessment rubric and CI/CD learning requirements. My contribution was to implement, test, verify and document the learner version across Days 1–3 on the [`workshop/Fahad` branch](https://github.com/FNafisa/awlawiya-Fahad/tree/workshop/Fahad).

**Training-program reference:** [SDAIA Academy on GitHub](https://github.com/SDAIAAcademy)  
**Workshop source and technical requirements:** [Software Engineering Practices for AI Systems](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop)

This is a student workshop exercise, **not an official SDAIA software product, operational service or endorsement**.
