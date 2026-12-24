#include <mpi.h>
#include <omp.h>
#include <stdio.h>
int main(int c, char **v) {
  int p, r, n, len, t = 0, sum; char h[MPI_MAX_PROCESSOR_NAME];
  MPI_Init_thread(&c, &v, MPI_THREAD_FUNNELED, &p);
  MPI_Comm_rank(MPI_COMM_WORLD, &r); MPI_Comm_size(MPI_COMM_WORLD, &n);
  MPI_Get_processor_name(h, &len);
  #pragma omp parallel reduction(+:t)
  t += 1;
  MPI_Allreduce(&t, &sum, 1, MPI_INT, MPI_SUM, MPI_COMM_WORLD);
  printf("rank %d/%d on %s: %d threads, gcc %s\n", r, n, h, t, __VERSION__);
  if (r == 0) printf("total threads %d\n", sum);
  MPI_Finalize(); return 0;
}
