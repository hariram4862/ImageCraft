#!/usr/bin/env bash

set -euo pipefail

python - <<'PY'
from app.db import init_db
import asyncio

asyncio.run(init_db())
PY
