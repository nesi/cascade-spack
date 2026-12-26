import os

from spack.package import *


class Gompi(BundlePackage):
    """The gompi toolchain: GCC, binutils and Open MPI, with the versions of gompi/2023a on Mahuika."""

    homepage = "https://docs.easybuild.io/common-toolchains/"

    version("2023a")

    with default_args(type=("build", "link", "run")):
        depends_on("zlib@1.2.13")
        depends_on("numactl@2.0.16")
        depends_on("hwloc@2.9.1 ~libxml2")
        depends_on("libevent@2.1.12 ~openssl")
        depends_on("pmix@4.2.2")
        # InfiniBand between nodes, and XPMEM and CMA inside a node
        depends_on("ucx@1.18.1 +verbs +rc +ud +dc +dm +ib_hw_tm +mlx5_dv +rdmacm +thread_multiple")
        depends_on("ucx +xpmem +cma")
        depends_on("ucc@1.3.0")
        depends_on("openmpi@4.1.5 fabrics=ucx,ucc schedulers=tm %gcc@12.3.0")
    depends_on("binutils@2.40 +gas +ld %gcc@11.5.0", type="run")

    requires("%gcc@12.3.0")

    def setup_run_environment(self, env):
        # Load the compiler too, so that people can compile their own code
        env.prepend_path("PATH", os.path.dirname(self.compiler.cc))
