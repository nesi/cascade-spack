#!/bin/bash
# Update the shared folder on Cascade to what is on GitHub. Does not install anything.
set -eo pipefail
umask 002
cd "$(dirname "${BASH_SOURCE[0]}")"
git -c safe.directory="$PWD" pull --ff-only
