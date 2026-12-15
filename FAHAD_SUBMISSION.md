# Awlawiya — Fahad's SDAIA workshop submission

**Submission branch:** [`workshop/Fahad`](https://github.com/FNafisa/awlawiya-Fahad/tree/workshop/Fahad)  
**Student:** Fahad Alnafisa  
**Project:** Awlawiya — AI-Based Support Ticket Prioritization  
**Program:** SDAIA Academy | Software Engineering Practices for AI Systems  
**Participation:** Individual  
**Status:** Day 1 and Day 2 verified; D3.A regression and repair verified. D3 technical tests, Docker Compose and the `awlawiya-stage-3` artifact have been verified in [run 49533232539](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49533232539). D3.B human review and D3.C release remain outstanding.

This page is the **branch-based handoff**. The repository's `main` branch is the starter source and is **not** the link to use for the workshop submission at this stage.

## Student deliverables — on this branch

| Deliverable | Location |
|---|---|
| Working notebook for all three days | [`notebooks/Awlawiya.ipynb`](notebooks/Awlawiya.ipynb) |
| Project overview, SDAIA badge and repository layout | [`README.md`](README.md) |
| Application, Docker and delivery architecture | [`ARCHITECTURE.md`](ARCHITECTURE.md) |
| GitHub Actions CI/CD | [`.github/workflows/workshop.yml`](.github/workflows/workshop.yml) |
| Notebook-to-project generation | [`tools/materialize.py`](tools/materialize.py) |
| Instructor rubric-aligned evidence audit | [`docs/AWLAWIYA_TECHNICAL_AUDIT.md`](docs/AWLAWIYA_TECHNICAL_AUDIT.md) |
| Code review request (not an approval) | [Pull Request #1](https://github.com/FNafisa/awlawiya-Fahad/pull/1) |

## Repository tree vs generated application

The instructor's notebook-first workflow deliberately keeps the generated application files **inside the GitHub Actions artifact** instead of copying them to the branch root. This avoids two competing versions of the same code. Open the notebook to inspect or edit `app/main.py`, `app/domain.py`, `model/priority.json`, the tests, Dockerfile and Compose configuration in their marked project-file cells.

```text
awlawiya-Fahad/  (submitted branch)
├── FAHAD_SUBMISSION.md             This handoff
├── README.md                       Project overview, evidence, repository structure
├── ARCHITECTURE.md                 API and deployment diagrams
├── notebooks/Awlawiya.ipynb       Single source for app, tests, Docker and review
├── .github/workflows/workshop.yml Compile, pytest, Docker checks, review and release jobs
├── tools/materialize.py           Generates deployable project
└── docs/AWLAWIYA_TECHNICAL_AUDIT.md

awlawiya-stage-3/  (GitHub Actions downloadable artifact, not a source folder)
├── app/                             FastAPI, domain, adapter, settings
├── model/priority.json
├── tests/
├── scripts/smoke.py
├── Dockerfile
├── compose.yaml
├── pyproject.toml
└── REVIEW.md
```

## Recorded results

| Stage | Evidence | Outcome |
|---|---|---|
| Day 1 | [Day 1 passing workflow](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49505120443) | API contract and tests |
| Day 2 | [Day 2 Compose run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49526541422) | 14 tests; Docker Compose HTTP smoke; host `127.0.0.1:8081`; nonempty image title |
| D3.A compile | [Compile gate run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528332480) | Python compilation passed |
| D3.A controlled regression | [Intentional red run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528601536) | Expected: 13 passed, 1 failed at score 0.5 |
| D3.A repair | [Repaired run](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49528729652) | 14 tests, Ruff and mypy passed |
| D3 technical build | [Run 49533232539](https://github.com/FNafisa/awlawiya-Fahad/actions/runs/49533232539) | 14 tests, Python compile, real Compose smoke, host-port and image-label checks passed; generated `awlawiya-stage-3` artifact ID `16876146338` |
| D3.B/D3.C | [Open peer/instructor review](https://github.com/FNafisa/awlawiya-Fahad/pull/1) | Review acceptance and release not yet completed |

## What remains for official release evidence

1. A **genuine independent code-review comment and acceptance**, with the student response recorded in the notebook's `REVIEW.md` cell. It currently reads `Reviewer decision: pending` by design.
2. A fully green check for the exact final commit. The CI workflow must not pretend review acceptance.
3. Merge the reviewed commit to `main`, then create `v1.0.0` (or the next unused version) pointing to the exact verified main commit.
4. Verify that the published GHCR image is pulled **by `@sha256` digest** in a fresh staging job and passes the HTTP checks; keep the artifact and run links.

**No human review, package digest, published release or staging PASS is claimed unless recorded as actual evidence.**

## Private submission information

The instructor asks students to send the GitHub branch URL, three-part **Arabic name** and certificate **email address** privately. Those details should be included in the private instructor message, **not** committed to the public repository.

- **Branch to send:** https://github.com/FNafisa/awlawiya-Fahad/tree/workshop/Fahad
- **Submission type:** Individual, not team.
- **Certificate email / complete Arabic name:** Provided privately to the instructor by the student.
