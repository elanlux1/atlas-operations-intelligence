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
