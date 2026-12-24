program hybrid
  use mpi_f08
  use omp_lib
  implicit none
  integer :: r, n, t, s
  call MPI_Init(); call MPI_Comm_rank(MPI_COMM_WORLD, r); call MPI_Comm_size(MPI_COMM_WORLD, n)
  t = 0
  !$omp parallel reduction(+:t)
  t = t + 1
  !$omp end parallel
  call MPI_Allreduce(t, s, 1, MPI_INTEGER, MPI_SUM, MPI_COMM_WORLD)
  if (r == 0) print '(a,i0,a,i0)', 'fortran ranks ', n, ' total threads ', s
  call MPI_Finalize()
end program
