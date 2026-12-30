from spack.package import *


class Dbcsr(CMakePackage):
    """DBCSR, the sparse matrix library of CP2K."""

    homepage = "https://github.com/cp2k/dbcsr"
    url = "https://github.com/cp2k/dbcsr/releases/download/v2.10.0/dbcsr-2.10.0.tar.gz"

    version("2.10.0", sha256="3d897220fbb4498215331efad6905eb7744881b4cf04eb5c5fb4db7c48a56ef9")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.22:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python@3:", type="build")

    depends_on("mpi")
    depends_on("blas")
    depends_on("lapack")
    depends_on("libxs@1:")
    depends_on("libxsmm@2:")

    def cmake_args(self):
        return [
            self.define("BUILD_SHARED_LIBS", True),
            self.define("BUILD_TESTING", False),
            self.define("USE_MPI", True),
            self.define("USE_OPENMP", True),
            self.define("USE_LIBXS", True),
            self.define("USE_LIBXSMM", True),
            self.define("WITH_C_API", True),
            self.define("WITH_EXAMPLES", False),
            self.define("BLAS_FOUND", True),
            self.define("BLAS_LIBRARIES", self.spec["blas"].libs),
            self.define("LAPACK_FOUND", True),
            self.define("LAPACK_LIBRARIES", self.spec["lapack"].libs),
        ]
