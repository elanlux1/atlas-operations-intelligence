# Atlas local foundation

2026-12-23 · ENG-00 and ENG-01 · All companies and people are fictional.

Run from the standalone repository root in a POSIX shell with Docker Desktop, Compose v2 and OpenSSL. Initial builds download images and packages. Node and Python run inside Docker. Keep Docker access private. Use a fresh project volume and keep its password in the ignored local file. Run this once per checkout. The command refuses to overwrite an existing file.

```sh
(umask 077; set -C; printf 'POSTGRES_PASSWORD=%s\n' "$(openssl rand -hex 32)" > .env)
docker compose --profile offline config -q
docker compose build api importer web
docker compose run --rm importer sh -c 'ruff check . && mypy --strict . && python -m unittest -v'
docker compose run --rm importer
docker compose up -d api web
docker compose ps
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:5173/
```

Wait for startup before probing. The shell and API are isolated from the internal database network. The health endpoint checks the API process only. Stop with `docker compose down`. This retains the local PostgreSQL volume. Changing the password in the file after initialisation will not rotate the stored password.

## Import boundary

Only the offline importer can read the eight individually mounted TD-002 files. [Manifest](../../backend/sources.json) paths and fingerprints identify the approved snapshot. The importer validates Git blobs and SHA-256, applies [schema 001](../../backend/001_history.sql), archives bytes and records and builds historical views in one transaction. Repeating the command checks the same snapshot and preserves the original import times. On failure check the mount paths, permissions and pinned version. Never replace missing rows or relax hash checks. A new source version needs separate review and migration.

The integration test rolls back. It checks interruption, repeat import, append-only protection, row counts, blanks and relationship anomalies. Counts combine different record types and cannot measure investigations or business impact. [TD-002](SOURCE_FEASIBILITY_AUDIT.md) lists gaps. [ENG-02](LOCAL_SECURITY_REVIEW.md) must pass before any data access through the application.

## Local verification log

The engineering lead checked the standalone macOS checkout, created the feature branch, integrated Compose and ran Docker checks. Backend/Data implemented the importer, views, health endpoint and tests. Frontend prepared the npm scripts and dependency list. The lead finished the shell, lockfile and tests after the frontend task stalled. Security/QA independently checked inputs and isolation and proposed the next access gate.

Selected command output, with local directories omitted.

```text
git rev-parse --show-toplevel
…/atlas-operations-intelligence
git remote -v
origin https://github.com/elanlux1/atlas-operations-intelligence.git (fetch)
origin https://github.com/elanlux1/atlas-operations-intelligence.git (push)
git status --short --branch
## main...origin/main
git rev-parse HEAD
366e65932ff01851e8d92e4ff03cf6e492c40010
git fetch origin main
 * branch            main       -> FETCH_HEAD
git rev-list --left-right --count HEAD...origin/main
0	0
git switch -c feature/atlas-mvp-foundation
Switched to a new branch 'feature/atlas-mvp-foundation'
docker context show
desktop-linux
docker version
Server: Docker Desktop 4.41.2 (191736)
 Engine:
  Version:          28.1.1
docker compose version
Docker Compose version v2.35.1-desktop.1
python3 --version
Python 3.9.6
python3 -m pip --version
pip 21.2.4 … (python 3.9)
docker run --rm node:24-bookworm-slim sh -c 'node --version && npm --version'
v24.24.0
11.21.3
curl -fsS http://127.0.0.1:8000/health
{"status":"ok"}
curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8000/docs
404
```

Host Node and npm were absent. Docker socket access required local permission. The API answered after startup. Installed Python metadata and license files showed MIT, BSD, PSF, MPL-2.0 (pathspec), LGPL (psycopg and binary package) and MIT or Apache-2.0 (sniffio). Review bundled libraries and image terms separately before redistribution.

The npm lockfile reports MIT for React, React DOM, Scheduler and type packages, Apache-2.0 for TypeScript and MIT or Apache-2.0 for Biome. The web Docker build runs `npm run check` before pruning development dependencies.

The initial mypy run flagged the missing type for the counts dictionary. After the annotation fix, the following ran on the local volume.

```text
docker compose run --rm importer sh -c 'python --version && ruff check . && mypy --strict . && python -m unittest -v && python -m importer && python -m importer'
Python 3.12.16
All checks passed!
Success: no issues found in 3 source files
Ran 2 tests in 9.933s

OK
Historical import verified 59239 records
Historical import verified 59239 records
```

The test verified 43,565 shipments, 1,865 exceptions, 1,169 tickets, 5,957 status events, 5,401 activities, 157 reopen events and 189 proactive and 936 reactive shortage cases. Ticket-to-exception checks found 1,121 valid references, 45 blanks and 3 broken references. One activity lacked a matching ticket and two conflicted on shipment. All three raw references were retained with null validated links.

`docker compose up -d --build web` passed lint (one informational template-literal suggestion), TypeScript, build and the single Node HTTP test. The loopback GET returned the disabled-access page. `docker compose ps` showed only 127.0.0.1 ports 5173 and 8000, with a healthy unpublished database. `docker compose exec -T db postgres --version` returned PostgreSQL 17.12. These checks cover the shell and health endpoint only.

## Isolated security checks

Run `./scripts/security-check.sh` from the repository. This requires the cached `atlas-foundation-importer:latest` from `docker compose build importer`, the local PostgreSQL image, Compose with !override support, and OpenSSL. Rebuild the importer after changing dependency pins. No test accounts or certificates need to be supplied.

The script uses a unique project, a random database password and a temporary PostgreSQL data directory in memory. It mounts the current backend and eight approved inputs read-only. Only the test container can reach its own loopback HTTPS listener. The script creates a short-lived certificate under an ignored directory and removes its test project and certificate files on exit. It makes no system trust changes.

Use this script for the full suite. Ordinary importer tests skip the disposable login, audit database and TLS checks. Never set PGDATABASE to atlas_security_test on a shared cluster. The tests commit temporary roles and grants, then remove them. See the [security review](LOCAL_SECURITY_REVIEW.md) for limitations.
