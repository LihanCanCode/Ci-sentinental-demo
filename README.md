# CI Sentinel — Demo Repo

Seeded target repo for the CI Sentinel agent demo. Contains two intentional scenarios:

- **`pricing.py`** — a deterministic real bug (`apply_discount` is missing a `/100` conversion). CI always fails on `main` until CI Sentinel opens a fix PR.
- **`notifications.py`** — a genuine, unlocked read-copy-write race condition. Normally passes; fails reliably when the CI run is triggered with `FORCE_FLAKE=1` (used to trigger the flaky-path demo on demand instead of waiting on nondeterministic thread scheduling).

This repo is intentionally separate from the agent codebase — CI Sentinel treats it as a third-party target repo it doesn't own, the same way it would treat any real user's repo.
