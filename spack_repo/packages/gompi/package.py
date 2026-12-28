import os

from spack.package import *


class Gompi(BundlePackage):
    """The gompi toolchain: GCC, binutils and Open MPI. 2023a has the versions of gompi/2023a on Mahuika, and
    2026.1 those of EasyBuild."""

    homepage = "https://docs.easybuild.io/common-toolchains/"

    version("2026.1")
    version("2023a")

    depends_on("openmpi@4.1.5 %gcc@12.3.0", type=("build", "link", "run"), when="@2023a")
    depends_on("binutils@2.40 +gas +ld %gcc@12.3.0", type="run", when="@2023a")

    requires("%gcc@12.3.0", when="@2023a")

    depends_on("openmpi@5.0.10 %gcc@15.2.0", type=("build", "link", "run"), when="@2026.1")
    depends_on("binutils@2.45 +gas +ld %gcc@15.2.0", type="run", when="@2026.1")
    requires("%gcc@15.2.0", when="@2026.1")

    @when("@2023a")
    def setup_run_environment(self, env):
        # Load the compiler too, so that people can compile their own code
        env.prepend_path("PATH", os.path.dirname(self.compiler.cc))

    @run_after("install", when="@2026.1")
    @when("@2026.1")
    def save_compiler(self):
        # Only the environment knows where GCC 15.2.0 is, and "spack load" needs to know it later
        with open(join_path(self.prefix, "compiler"), "w") as f:
            f.write(os.path.dirname(os.path.dirname(self.compiler.cc)))

    @when("@2026.1")
    def setup_run_environment(self, env):
        with open(join_path(self.prefix, "compiler")) as f:
            gcc = f.read()
        env.prepend_path("PATH", join_path(gcc, "bin"))
        env.prepend_path("LD_LIBRARY_PATH", join_path(gcc, "lib64"))
