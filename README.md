# Docker for Data Engineers

Starter repo for the Docker and CI/CD workshop (Aviva Data Engineering cohort, Fri 11 Dec).
Your step-by-step instructions are in the learner brief your trainer shares.

## Open it

1. Click **Use this template**, then **Create a new repository**. Create the copy under your own GitHub account and make it **Public** (the CI/CD part needs this).
2. In your copy, click **Code**, then the **Codespaces** tab, then **Create codespace on main**.
3. Wait until the terminal at the bottom is ready (the first start takes a few minutes).

Everything runs inside the codespace. You don't need to install anything on your laptop.

## What's in here

| Path | What it is |
|---|---|
| `pipeline.py` | A small extract-and-transform pipeline: category revenue per month from Pagila, written to a CSV |
| `requirements.txt` | The Python packages the pipeline needs, with pinned versions |
| `requirements-dev.txt` | Everything in requirements.txt, plus pytest for development. Never goes into the image |
| `tests/` | pytest tests for the pipeline's transform step. They need no database |
| `pytest.ini` | Tells pytest where the tests and the code are |
| `Dockerfile` | The recipe for the pipeline image. You fill it in during the workshop |
| `.dockerignore` | Files that never go into an image, including `.env` and the tests |
| `.env.example` | The pipeline's settings. Copy it to `.env`, which Git ignores |
| `docker-compose.yml` | The database and the pipeline together. Your trainer demonstrates it |
| `db/init/` | SQL that loads Pagila into a fresh Postgres container, in a schema called `main` |
| `output/` | Where the pipeline writes its CSV files |
| `break-fix/` | A copy of the set-up with three faults planted in it, for the pairs exercise |

You add `.github/workflows/ci.yml` yourself in the CI/CD part of the workshop.

## Handy commands

```bash
docker ps -a                      # containers, running and stopped
docker images                     # images on this machine
docker logs <name>                # what a container printed
docker stop <name>                # stop a container
docker rm <name>                  # remove a stopped container

docker compose up --build -d      # build and start everything in the background
docker compose ps -a              # services and their state
docker compose logs pipeline      # what the pipeline printed
docker compose down               # stop and remove the containers (data kept)
docker compose down -v            # ...and delete the database volume (fresh Pagila next time)

pytest                            # run the tests
```

## Credits

Pagila (`db/init/01-pagila-schema.sql`, `02-pagila-data.sql`) is by Devrim Gündüz, release `pagila-v3.1.0`, used under the licence in `db/LICENSE-pagila.txt`.
