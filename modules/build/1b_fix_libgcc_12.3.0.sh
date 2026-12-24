#!/bin/bash
# Step 1b: let programs built with GCC 12.3.0 start on the compute nodes.
# GCC 12.3.0 was built on login04, which has a newer glibc than the compute nodes. Its libgcc_s.so.1
# needs a function they lack (_dl_find_object), so programs like VASP stop there with
# "version `GLIBC_2.35' not found". NIWA's GCC 12.2.0 has the same library without that need, so use
# a copy of it. The original stays next to it as libgcc_s.so.1.orig.
# The compilers themselves still only run on the login nodes. Run this again if GCC 12.3.0 is rebuilt.
set -eo pipefail
I=${1:-/reannz/project/reannz40001/spack_environments/modules/install/linux-rocky9-x86_64_v3}
NEW=/opt/niwa/spack/spack_v0.23_2025.05.1/spack/opt/spack/linux-rocky9-x86_64_v3/gcc-11.5.0/gcc-12.2.0-3mfsmpw6nu7pld6rcad7eiwn5ebyysp5/lib64/libgcc_s.so.1
too_new() { objdump -T "$1" | grep 'GLIBC_2\.35' > /dev/null; }

for f in $NEW $I/gcc-11.5.0/gcc-12.3.0-*/lib64/libgcc_s.so.1 $I/gcc-12.3.0/gcc-runtime-12.3.0-*/lib/libgcc_s.so.1; do
  [ -f "$f" ] || { echo "missing: $f"; exit 1; }
  if ! too_new "$f"; then
    echo "works on compute nodes: $f"
  elif [ "$f" = "$NEW" ]; then
    echo "needs the newer glibc too: $f"; exit 1
  else
    cp -p "$f" "$f.orig"
    cp "$NEW" "$f.new"
    mv "$f.new" "$f"
    echo "replaced: $f"
  fi
done
