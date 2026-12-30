from spack.package import *


class Plumed(AutotoolsPackage):
    """PLUMED, a library for enhanced sampling and free energy calculations in molecular dynamics."""

    homepage = "https://www.plumed.org"
    url = "https://github.com/plumed/plumed2/archive/v2.10.3.tar.gz"

    version("2.10.3", sha256="c1ffd32372a368ec02c944de1741ef4d2dd37a341c4bc487ac229401ecf5ec96")

    variant("mpi", default=True, description="Use MPI")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")

    depends_on("mpi", when="+mpi")
    depends_on("blas")
    depends_on("lapack")
    depends_on("gsl")
    depends_on("zlib-api")

    def configure_args(self):
        maths = self.spec["lapack"].libs + self.spec["blas"].libs + self.spec["gsl"].libs
        cxx = self.spec["mpi"].mpicxx if self.spec.satisfies("+mpi") else spack_cxx
        return [
            f"CXX={cxx}",
            f"LDFLAGS={maths.search_flags}",
            f"LIBS={maths.link_flags}",
            *self.enable_or_disable("mpi"),
            "--enable-gsl",
            "--enable-modules=all",
            "--disable-ld-r",
            "--disable-python",
        ]

    def setup_run_environment(self, env):
        env.set("PLUMED_KERNEL", join_path(self.prefix.lib, "libplumedKernel.so"))
