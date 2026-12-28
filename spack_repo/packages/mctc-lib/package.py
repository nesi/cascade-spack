from spack.package import *


class MctcLib(CMakePackage):
    """Modular computation tool chain library for quantum chemistry file IO."""

    homepage = "https://github.com/grimme-lab/mctc-lib"
    url = "https://github.com/grimme-lab/mctc-lib/archive/v0.5.1.tar.gz"

    license("Apache-2.0")

    version("0.5.1", sha256="c0b3ed75546ca6382f18b5569ce3f80c916537aaf02b208662bce6eb53338350")

    depends_on("c", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.14:", type="build")

    def cmake_args(self):
        return [self.define("BUILD_SHARED_LIBS", True)]
