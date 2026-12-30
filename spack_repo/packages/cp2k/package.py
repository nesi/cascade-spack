from spack.package import *


class Cp2k(CMakePackage):
    """CP2K, a quantum chemistry and solid state physics program, with the libraries of foss 2023a."""

    homepage = "https://www.cp2k.org"
    url = "https://github.com/cp2k/cp2k/releases/download/v2026.2/cp2k-2026.2.tar.bz2"

    version("2026.2", sha256="f9bd86f580f57a53a0768c0045d1417f9f9a1d66d851ed7f662f496200043373")

    requires("%gcc@12.3.0")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    with default_args(type="build"):
        depends_on("cmake@3.24:")
        depends_on("pkgconfig")
        depends_on("python@3:")

    depends_on("foss@2023a")
    depends_on("mpi")
    depends_on("blas")
    depends_on("lapack")
    depends_on("scalapack")
    depends_on("fftw-api@3")
    depends_on("dbcsr@2.10")
    depends_on("elpa@2024.03.001 +openmp")
    depends_on("libint@2.13.1")
    depends_on("libxc@7.0.0 +kxc")
    depends_on("libxs@1:")
    depends_on("libxsmm@2:")
    depends_on("spglib@2.5.0")

    def cmake_args(self):
        spec = self.spec
        return [
            self.define("BUILD_SHARED_LIBS", True),
            self.define("CP2K_USE_MPI", True),
            self.define("CP2K_USE_FFTW3", True),
            self.define("CP2K_USE_LIBXS", True),
            self.define("CP2K_USE_LIBXSMM", True),
            self.define("CP2K_USE_LIBXC", True),
            self.define("CP2K_USE_LIBINT2", True),
            self.define("CP2K_USE_ELPA", True),
            self.define("CP2K_USE_SPGLIB", True),
            self.define("CP2K_BLAS_VENDOR", "FlexiBLAS"),
            self.define("CP2K_BLAS_INCLUDE_DIRS", spec["blas"].prefix.include),
            self.define("CP2K_BLAS_LINK_LIBRARIES", spec["blas"].libs),
            self.define("CP2K_SCALAPACK_VENDOR", "GENERIC"),
            self.define("CP2K_SCALAPACK_FOUND", True),
            self.define("CP2K_SCALAPACK_LINK_LIBRARIES", spec["scalapack"].libs),
        ]
