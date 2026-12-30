from spack.package import *


class Libxs(CMakePackage):
    """LIBXS, the memory, threading and matrix building blocks that CP2K and DBCSR use."""

    homepage = "https://libxs.readthedocs.io"
    url = "https://github.com/hfp/libxs/releases/download/1.0.0/libxs-1.0.0.tar.gz"

    version("1.0.0", sha256="de26f50cb986a2f0e4f92c0eb489d40a44f7e4c5acd22751a6cfa2829dabd04d")

    depends_on("c", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.13:", type="build")

    def cmake_args(self):
        return [
            self.define("BUILD_SHARED_LIBS", True),
            self.define("LIBXS_FORTRAN", True),
        ]
