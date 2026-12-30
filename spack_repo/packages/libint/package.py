import glob

from spack.package import *


class Libint(CMakePackage):
    """Libint, the electron repulsion integrals for hybrid functionals. This is the source that the CP2K
    developers prepare for CP2K, up to angular momentum 5."""

    homepage = "https://github.com/evaleev/libint"
    url = "https://www.cp2k.org/static/downloads/libint-v2.13.1-cp2k-lmax-5.tar.xz"

    version("2.13.1", sha256="527000f915bea9879391273b96689a8c2b98beeec37cb64637e3c11dd421a5e8")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.19:", type="build")
    depends_on("python@3:", type="build")
    depends_on("eigen@3.4")

    def patch(self):
        for name in glob.glob("lib/basis/*[*]*"):
            force_remove(name)

    def cmake_args(self):
        return [
            self.define("BUILD_SHARED_LIBS", True),
            self.define("BUILD_TESTING", False),
            self.define("LIBINT2_ENABLE_FORTRAN", True),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_Boost", True),
        ]
