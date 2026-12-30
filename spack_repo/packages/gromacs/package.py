from spack.package import *
from spack.pkg.builtin.gromacs import CMakeBuilder as BuiltinCMakeBuilder
from spack.pkg.builtin.gromacs import Gromacs as BuiltinGromacs


class Gromacs(BuiltinGromacs):
    __doc__ = BuiltinGromacs.__doc__

    version("2026.4", sha256="58eda60979b124fcf9dff8b1b63cedfbc72fdb36d99e921dc1bdc310571098b6")

    depends_on("cmake@3.28:", type="build", when="@2025:")

    with when("@2026.4 ~cuda"):
        depends_on("foss@2023a")
        depends_on("plumed@2.10.3", type="run")
        requires("%gcc@12.3.0")

    with when("@2026.4 +cp2k"):
        depends_on("cp2k@2026.2")
        depends_on("pkgconfig", type="build")


class CMakeBuilder(BuiltinCMakeBuilder):
    def cmake_args(self):
        args = super().cmake_args()
        if self.spec.satisfies("@2026:"):
            args.extend([self.define("GMX_USE_PLUMED", "ON"), self.define("GMX_NNPOT", "OFF")])
        return args

    @run_after("install", when="@2026: +mpi ~cp2k")
    def install_gmx(self):
        args = self.std_cmake_args + self.cmake_args()
        args += [
            self.define("GMX_MPI", False),
            self.define("GMX_THREAD_MPI", True),
            self.define("GMXAPI", False),
            self.define("GMX_INSTALL_NBLIB_API", False),
        ]
        with working_dir(join_path(self.stage.path, "build-gmx"), create=True):
            cmake(self.stage.source_path, *args)
            make()
            make("install")
