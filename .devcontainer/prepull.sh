#!/usr/bin/env bash
# Downloads the images used in the workshop while the codespace is being created,
# so nobody waits for downloads during the session. Failures here are harmless:
# Docker downloads any missing image the first time it is used.
for i in $(seq 1 30); do
  docker info > /dev/null 2>&1 && break
  sleep 2
done
for image in hello-world python:3.12-slim postgres:16; do
  docker pull "$image" || echo "Could not pre-pull $image; it will download when first used."
done
exit 0
