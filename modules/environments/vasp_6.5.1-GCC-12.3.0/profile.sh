# Script to source in order to setup VASP 6.5.1 for CPUs (vasp_std, vasp_gam and vasp_ncl),
# built with GCC 12.3.0 and Open MPI 4.1.5
#
# Example for a PBS job with 32 MPI ranks:
#   #PBS -l select=1:ncpus=64:mpiprocs=32:ompthreads=1:mem=128gb
#   . /reannz/project/reannz40001/spack_environments/profiles/vasp_6.5.1-GCC-12.3.0.sh
#   cd $PBS_O_WORKDIR
#   mpirun vasp_std
# ncpus is twice the number of ranks, because PBS counts hardware threads and a core has two.
# ompthreads is the number of OpenMP threads per MPI rank. PBS copies it to OMP_NUM_THREADS.
#
# VASP 6.5.1 can hang at the end of a BSE calculation with IBSE = 3 if BSEPREC is not in the INCAR. Set it, for
# example to its default: BSEPREC = Medium

export PATH=@vasp@/bin:@openmpi@/bin:$PATH
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1}
# Open MPI was built with a newer UCX, its network library, than the compute nodes have. It works there, but UCX
# would print two warnings for every MPI rank. This hides them and still shows errors
export UCX_LOG_LEVEL=${UCX_LOG_LEVEL:-error}
