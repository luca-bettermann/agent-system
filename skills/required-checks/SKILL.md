---
name: required-checks
description: >-
  Required-checks seam for scope: the checks an issue must carry for
  refactors, hot paths, runtime behaviour and visible change.
license: MIT
metadata:
  extends: scope
---

# Required checks

- A refactor's criteria list the behaviour a person sees that it keeps,
  each checked old against new.
- Work on a bulk or hot path, or a key screen, carries time and memory
  budgets, measured on realistic data in a running environment, outside
  CI.
- Runtime behaviour is checked in a running environment.
- A visible change is ready only with its agreed mock-up (`prototype`).
