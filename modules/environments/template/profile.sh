# Script to source in order to setup NAME VERSION, built with GCC 12.3.0 and Open MPI 4.1.5
#
# Example for a PBS job with 32 MPI ranks:
#   #PBS -l select=1:ncpus=64:mpiprocs=32:ompthreads=1:mem=64gb
#   . /reannz/project/reannz40001/spack_environments/profiles/NAME_VERSION.sh
#   cd $PBS_O_WORKDIR
#   mpirun PROGRAM
# ncpus is twice the number of ranks, because PBS counts hardware threads and a core has two.

export PATH=@NAME@/bin:@openmpi@/bin:$PATH
