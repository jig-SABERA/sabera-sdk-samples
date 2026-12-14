#!/usr/bin/env bash
set -euo pipefail

gradle_log=$(mktemp)
trap 'rm -f "$gradle_log"' EXIT

for attempt in 1 2 3; do
  if ./gradlew "$@" 2>&1 | tee "$gradle_log"; then
    exit 0
  else
    result=("${PIPESTATUS[@]}")
  fi

  if ((result[1] != 0)); then
    exit "${result[1]}"
  fi

  if ((attempt == 3)) || ! grep -Fq 'Received status code 429 from server' "$gradle_log"; then
    exit "${result[0]}"
  fi

  delay=$((attempt * 15))
  printf 'Gradle received HTTP 429. Retrying in %s seconds.\n' "$delay" >&2
  sleep "$delay"
done
