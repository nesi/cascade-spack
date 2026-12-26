import os

from spack.package import *


class Foss(BundlePackage):
    """The foss toolchain: gompi (GCC and Open MPI), FlexiBLAS (with OpenBLAS and BLIS), FFTW and ScaLAPACK, with
    the versions of foss/2023a on Mahuika."""

    homepage = "https://docs.easybuild.io/common-toolchains/"

    version("2023a")

    with default_args(type=("build", "link", "run")):
        depends_on("gompi@2023a")
        depends_on("flexiblas@3.3.1 %gcc@12.3.0")
        depends_on("fftw@3.3.10 %gcc@12.3.0 +mpi +openmp precision=float,double,long_double")
        depends_on("netlib-scalapack@2.2.0 %gcc@12.3.0")

    # Everything uses FlexiBLAS for BLAS and LAPACK, not the OpenBLAS below it
    requires("^[virtuals=blas,lapack] flexiblas")
    requires("%gcc@12.3.0")

    def setup_run_environment(self, env):
        # Let compilers and programs find the libraries, as the module on Mahuika does
        for name in ("flexiblas", "fftw", "netlib-scalapack"):
            prefix = self.spec[name].prefix
            for path in (prefix.include, prefix.include.flexiblas):
                if os.path.isdir(path):
                    env.prepend_path("CPATH", path)
            for path in (prefix.lib, prefix.lib64):
                if os.path.isdir(path):
                    env.prepend_path("LIBRARY_PATH", path)
                    env.prepend_path("LD_LIBRARY_PATH", path)
