# Atlas development and delivery checks

Atlas is a fictional local demonstration. [D-27](../../DECISIONS.md) and the [access gate](LOCAL_SECURITY_REVIEW.md) apply. The workflows have no hosting, registry or production credentials.

## Continuous integration (ENG-14)

[Atlas CI](../../.github/workflows/ci.yml) runs on branch pushes, pull requests and manual dispatch. The token can read repository contents only. Checkout is pinned to a commit and does not retain credentials. Superseded runs on the same event and ref are cancelled. Use the standard hosted Ubuntu runner for this public repository. Never attach an untrusted pull request to a developer machine or supply it with secrets.

1. The policy job checks scripts, whitespace, the D-28 regression cases and each new non-merge commit against its own index. Older history is exempt from the message convention. Reviewers still compare the actual change with its subject.
2. The integration job builds both Dockerfiles. The web build runs npm ci, Biome, TypeScript and Node tests. The backend build verifies pinned packages with pip check. The isolated suite runs Ruff, strict mypy, source checks, import and permission tests, HTTPS and audit checks against temporary PostgreSQL. Only the eight TD-002 files enter the test database. No source payloads, database dumps or credentials are uploaded as artifacts.
3. For local reproduction from the repository root with Git, Python 3, OpenSSL and Docker Compose as described in [the local guide](LOCAL_RUN.md), run the commands below. Set BASE to the reviewed base SHA to check a specific range. Check out the exact revision in a clean tree for a reproducible result. Initial builds require package and image downloads.

```sh
./scripts/check-revision.sh
./scripts/ci.sh
```

Review failure logs before retrying. Do not waive denied-access tests or regenerate input hashes to fix a failure. Require the policy and integration checks in branch protection after review. Branch protection and merge settings are managed separately.

## Local delivery (ENG-15)

Every successful integration run starts the two built image IDs on temporary IPv4 loopback ports. No deploy job receives a registry token, production credentials, CSV mounts or database connectivity. The containers run with read-only filesystems, dropped capabilities and a temporary directory. The [smoke probes](../../scripts/smoke.py) check health, the restricted shell and denied routes. A failed check stops the candidate. A normal CI success also removes the candidate.

To keep a candidate on a developer Mac after review, use a clean checkout and pass the full reviewed commit ID. Use a local Docker socket. This command reruns policy, build and test gates. It will refuse a different HEAD, a dirty tree or a CI environment.

```sh
./scripts/ci.sh --deploy-local <reviewed-full-commit-id>
```

Replace the placeholder including brackets. Save the two printed localhost URLs, revision, image IDs and stop command. The existing demonstration stays available on its original ports. To roll back, run the printed stop command for the candidate and return to the previous URLs. The candidate has no database migrations or persistent state. If interrupted, inspect `docker ps --filter label=atlas.delivery=local` and stop only the affected container IDs.

The GitHub workflow rehearses delivery on the runner only. It never deploys to a developer machine. No service is exposed publicly. Hosting, a registry, deployment credentials, retention, production rollback and environment approvals require a separate decision.
