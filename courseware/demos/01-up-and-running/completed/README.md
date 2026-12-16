# Court Docket Service

Docket entries and response deadlines for the litigation team's matters: courts, matters, the
entries filed in each, and the deadline each entry sets for the other side's response.

## Requirements

- Python 3.11 or later
- Git

## Set up

```powershell
py -m venv .venv
```

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

The first command makes `.venv` with the Python that `py` starts, normally the newest installed;
without `py`, use `python -m venv .venv`. `requirements.txt` pins every package, the development
tools included. The service itself isn't installed: the tests find it in `src/` (`pythonpath` in
`pyproject.toml`), and `fastapi dev` loads it from the path it's given.

## Run the tests and checks

```powershell
.venv\Scripts\python -m pytest
```

```powershell
.venv\Scripts\python -m ruff check
```

```powershell
.venv\Scripts\python -m ruff format --check
```

```powershell
.venv\Scripts\python scripts/check_dependencies.py
```

The same checks run in CI on every pull request (`.github/workflows/ci.yml`).

## Run the service

```powershell
.venv\Scripts\python -m fastapi dev src/dockets/main.py
```

The API docs are at http://127.0.0.1:8000/docs. On first start the service creates `dockets.db`
and seeds it with synthetic courts, matters, and entries (`src/dockets/seed.py`). Delete the file to
start over.

| Method and path | Purpose |
|---|---|
| `GET /health` | Liveness check |
| `GET /courts` | The courts |
| `GET /matters` | Matters, filtered by `status` (`open` or `closed`) and `court_id` |
| `POST /matters` | Open a matter (201) |
| `GET /matters/{matter_id}` | One matter |
| `POST /matters/{matter_id}/close` | Close a matter |
| `GET /matters/{matter_id}/entries` | The matter's docket entries, in filing order |
| `POST /matters/{matter_id}/entries` | Record an entry and the deadline it creates (201) |
| `GET /matters/{matter_id}/deadlines` | The matter's deadlines, earliest first |
| `GET /deadlines/upcoming?within_days=14` | Open matters' deadlines due from today through the next 1 to 90 days, each with `days_remaining` |
| `GET /deadlines/overdue` | Open matters' deadlines due before today, the most overdue first |

Record a motion on a matter:

```powershell
$body = '{"entry_type":"motion","filed_on":"2026-12-14","served_on":"2026-12-14","description":"Motion to compel"}'
```

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/matters/MAT-1001/entries `
  -ContentType "application/json" -Body $body
```

## Configuration

Settings come from environment variables prefixed with `DOCKETS_` (`src/dockets/config.py`):

| Variable | Default |
|---|---|
| `DOCKETS_DATABASE_URL` | `sqlite:///./dockets.db` |
| `DOCKETS_SEED_ON_STARTUP` | `true` |
| `DOCKETS_DEADLINE_RULES` | JSON object with every rule; defaults in `config.py` (see below) |

## Deadline rules

Recording an entry creates a deadline when its type has a rule and the entry has a `served_on`
date. The period counts calendar days from the service date.

| Entry type | Deadline kind | Rule | Days after service |
|---|---|---|---|
| `complaint` | `answer_due` | `answer-21d` | 21 |
| `motion` | `opposition_due` | `opposition-14d` | 14 |
| `opposition` | `reply_due` | `reply-7d` | 7 |

Other entry types create no deadline. An entry that needs service but has no `served_on` date gets
no deadline until one exists. Deadlines roll forward past weekends: a result that falls on a
Saturday or Sunday moves to the following Monday.

## Develop in a codespace

Open the repository in a codespace (**Code** > **Codespaces** > **Create codespace on main**). The
dev container (`.devcontainer/devcontainer.json`) creates `.venv` and installs `requirements.txt`
into it. Run the service in the codespace's terminal:

```bash
.venv/bin/python -m fastapi dev src/dockets/main.py
```

Codespaces forwards port 8000 and offers to open it in a browser tab. Add `/docs` to the address
for the API docs.

## Project layout

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and the decisions in [docs/adr/](docs/adr/).

## Dependencies

Every direct dependency must be listed in `dependency-policy.toml` with its license and approval
reference. `scripts/check_dependencies.py` fails the build when one isn't.

## Contributing

Open a pull request against `main` using the template. Every change needs a linked issue, tests,
and an approving review.
