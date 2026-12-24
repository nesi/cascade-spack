from spack.package import *


class Multicharge(CMakePackage):
    """Electronegativity equilibration model for atomic partial charges, used by DFT-D4."""

    homepage = "https://github.com/grimme-lab/multicharge"
    url = "https://github.com/grimme-lab/multicharge/archive/refs/tags/v0.3.0.tar.gz"

    license("Apache-2.0")

    version("0.3.0", sha256="2fcc1f80871f404f005e9db458ffaec95bb28a19516a0245278cd3175b63a6b2")

    depends_on("c", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.14:", type="build")
    depends_on("blas")
    depends_on("lapack")
    depends_on("mctc-lib")

    def cmake_args(self):
        args = [
            self.define("BUILD_SHARED_LIBS", True),
            # the tests would download another library from GitHub
            self.define("WITH_TESTS", False),
        ]
        if self.spec.satisfies("^[virtuals=blas] flexiblas"):
            args.append(self.define("BLA_VENDOR", "FlexiBLAS"))
        return args
