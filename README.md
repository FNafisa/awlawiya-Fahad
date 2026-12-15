# Awlawiya | AI-Based Support Ticket Prioritization

**Prepared by:** Fahad Alnafisa  
**Workshop:** Software Engineering Practices for AI Systems  
**Program:** SDAIA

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
| Day 2 | Docker and Docker Compose | Pending |
| Day 3 | CI/CD, Code Review and Release | Pending |

## How to reproduce

### Day 1 – Google Colab

1. Open the [Awlawiya Notebook](https://github.com/FNafisa/awlawiya-Fahad/blob/workshop/Fahad/notebooks/Awlawiya.ipynb) in Google Colab.
2. Set `STAGE = 1`.
3. Run the setup cells and the Day 1 sections sequentially.
4. Run the automated tests and review the API responses in D1.C.

### Docker Compose

The following steps will be verified during the upcoming
workshop stages.

1. Open the final merged notebook. *(Pending)*
2. Open the successful Stage 3 GitHub Actions run and download
   the `awlawiya-stage-3` artifact. *(Pending)*
3. Extract the artifact and run the following commands from
   its directory with Docker Compose available.

```sh
docker compose up --build --wait api
docker compose run --rm --no-deps smoke
docker compose down -v
```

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

### GitHub Actions

The Day 1 implementation was also successfully verified
through GitHub Actions.

- [Day 1 – Successful GitHub Actions Run #16](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49505120443)
- [Day 1 – Verified Commit](https://github.com/FNafisa/awlawiya-Fahad/commit/0342605f254b0f364dc7358707fbce640a33e787)

## Architecture and Evidence

### Design Decision

One of the design decisions that I appreciated during this
exercise is the separation of responsibilities between the
API, prediction logic, model loading and configuration.

For example, changing the location of the AI model only
requires updating the MODEL_PATH environment variable,
without having to modify the API routes or prediction logic.

This makes the application easier to maintain and allows
changes to be introduced independently.

### Limitations

The current implementation uses a pre-fitted model based
on synthetic data.

Although the automated tests confirm that the application
behaves as expected for the tested scenarios, they do not
measure the model's accuracy or its ability to generalize
to real-world support tickets.

### Project Evidence

| Evidence | Reference |
|----------|-----------|
| Day 1 – API Contract Review | [102862b](https://github.com/FNafisa/awlawiya-Fahad/commit/102862b7f90787acc5db59c4e196681da5a2852c) |
| Day 1 – Separation of Responsibilities | [c2c31db](https://github.com/FNafisa/awlawiya-Fahad/commit/c2c31dbea6e7e7f32c2c47a91735702d050015ca) |
| Day 1 – Testing and Verification | [0342605](https://github.com/FNafisa/awlawiya-Fahad/commit/0342605f254b0f364dc7358707fbce640a33e787) |
| Day 1 – Successful CI Run | [Run #16](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49505120443) |
| Architecture Documentation | Pending |
| Docker Compose Verification | Pending |
| HTTP Smoke Test | Pending |
| Live Host Port and Image Title | Pending |
| Reviewed Pull Request | Pending |
| Failed Regression Test | Pending |
| Repaired Regression Test | Pending |
| Tagged Release | Pending |
| Staging Verification | Pending |
| Published Image Digest | Pending |
| Final Commit SHA | Pending |
