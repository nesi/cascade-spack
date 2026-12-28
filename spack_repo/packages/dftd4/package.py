from spack.package import *


class Dftd4(CMakePackage):
    """Generally applicable atomic-charge dependent London dispersion correction (DFT-D4)."""

    homepage = "https://github.com/dftd4/dftd4"
    url = "https://github.com/dftd4/dftd4/archive/refs/tags/v3.7.0.tar.gz"

    license("LGPL-3.0-or-later")

    version("3.7.0", sha256="f00b244759eff2c4f54b80a40673440ce951b6ddfa5eee1f46124297e056f69c")
    version("3.5.0", sha256="69830a32be61e683f3246239bdbf6a5ab8a0c902c76716f215262d16082a9e6d")

    depends_on("c", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.14:", type="build")
    depends_on("blas")
    depends_on("lapack")
    # Installed as packages of their own, because otherwise DFT-D4 downloads mctc-lib 0.3.2 while
    # configuring, and VASP would load that next to the mctc-lib 0.5.1 it is linked to.
    depends_on("mctc-lib")
    depends_on("multicharge@0.3.0")

    def patch(self):
        # the tests would download another library from GitHub
        filter_file('find_package("mstore")', "", "CMakeLists.txt", string=True)
        filter_file('add_subdirectory("test")', "", "CMakeLists.txt", string=True)

    def cmake_args(self):
        args = [
            self.define("BUILD_SHARED_LIBS", True),
            self.define("WITH_API_V2", True),
            self.define("dftd4-module-dir", ""),
        ]
        if self.spec.satisfies("^[virtuals=blas] flexiblas"):
            args.append(self.define("BLA_VENDOR", "FlexiBLAS"))
        return args
