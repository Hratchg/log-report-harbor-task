#!/bin/bash
# Harbor verifier: grade the agent's output and emit the reward signal.
# Do NOT use `set -e` — a failing pytest must still let us write reward 0.
set -uo pipefail

mkdir -p /logs/verifier

# pytest + pytest-json-ctrf are baked into the environment image, so this runs
# fully offline. Absolute paths avoid any working-directory surprises.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# Always exit 0 so Harbor reads the reward from reward.txt rather than treating
# the verifier itself as crashed.
exit 0
