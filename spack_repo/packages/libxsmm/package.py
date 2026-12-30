from spack.package import *


class Libxsmm(CMakePackage):
    """LIBXSMM, fast kernels for small matrix multiplications."""

    homepage = "https://github.com/libxsmm/libxsmm"
    url = "https://github.com/libxsmm/libxsmm/archive/2.0.0.tar.gz"

    version("2.0.0", sha256="7e532dc5520f864ce6d7f44f3fd50365e3edb23da97dbdc54fd53845d86a290b")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.13:", type="build")
    depends_on("python@3:", type="build")

    def cmake_args(self):
        return [
            self.define("BUILD_SHARED_LIBS", True),
            self.define("LIBXSMM_FORTRAN", True),
        ]
