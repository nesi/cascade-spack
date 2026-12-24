#!/bin/bash
# Step 2: build Open MPI 4.1.5 with GCC 12.3.0, then write its profile script.
# Run on a login node (PMIx is built with the system GCC, and compute nodes lack /usr/bin/gfortran).
set -eo pipefail
B=/reannz/project/reannz40001/spack_environments
. $B/profiles/spack_reannz40001.sh
nice -n 10 spack install --no-cache --show-log-on-error -j 16 openmpi@4.1.5 schedulers=tm fabrics=ucx %gcc@12.3.0
GCC=$(spack location -i gcc@12.3.0)
MPI=$(spack location -i openmpi@4.1.5 %gcc@12.3.0)
cat > $B/profiles/openmpi_4.1.5-GCC-12.3.0.sh <<EOP
# Script to source in order to setup Open MPI 4.1.5 built with GCC 12.3.0

_gcc=$GCC
_mpi=$MPI

export PATH=\$_mpi/bin:\$_gcc/bin:\$PATH
export LD_LIBRARY_PATH=\$_mpi/lib:\$_gcc/lib64\${LD_LIBRARY_PATH:+:\$LD_LIBRARY_PATH}
export MANPATH=\$_mpi/share/man:\$_gcc/share/man:\$MANPATH
export PKG_CONFIG_PATH=\$_mpi/lib/pkgconfig\${PKG_CONFIG_PATH:+:\$PKG_CONFIG_PATH}
export CMAKE_PREFIX_PATH=\$_mpi\${CMAKE_PREFIX_PATH:+:\$CMAKE_PREFIX_PATH}

# use GCC 12.3.0 by default in builds (e.g. CMake, configure)
export CC=gcc CXX=g++ FC=gfortran F77=gfortran

unset _gcc _mpi
EOP
echo "wrote $B/profiles/openmpi_4.1.5-GCC-12.3.0.sh"
find $B/modules/modulefiles -type f 2>/dev/null | sort -u
