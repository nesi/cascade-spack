#!/bin/bash
# Find programs and libraries that cannot start on the compute nodes.
# usage: check_compute_nodes.sh FOLDER...
# login04 has a newer glibc than the compute nodes. Software built there can pick up functions that the
# compute nodes lack, and then stops with "version `GLIBC_2.35' not found".
bad=$(find "$@" -type f \( -name '*.so*' -o -perm -u+x \) -print0 | xargs -0 -r -P 4 -n 50 bash -c '
  for f; do
    if objdump -T "$f" 2>/dev/null | grep -E "GLIBC_2\.(3[5-9]|[4-9][0-9])" > /dev/null; then echo "$f"; fi
  done' _)
if [ -n "$bad" ]; then
  echo "These files need a newer glibc than the compute nodes have:"
  echo "$bad"
  exit 1
fi
echo "Nothing here needs a newer glibc than the compute nodes have."
