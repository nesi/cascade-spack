from spack.package import *
from spack.pkg.builtin.openmpi import Openmpi as BuiltinOpenmpi


class Openmpi(BuiltinOpenmpi):
    __doc__ = BuiltinOpenmpi.__doc__

    version("5.0.10", sha256="0acecc4fc218e5debdbcb8a41d182c6b0f1d29393015ed763b2a91d5d7374cc6")
    version("4.1.8", sha256="466f68e3132a1dc02710cc2011fafced8336d98359fa2dae4dddcfd5719f12a9")

    with when("@4.1.5,4.1.8 ~cuda"):
        requires("fabrics=ucx,ucc schedulers=tm +internal-pmix +internal-hwloc +internal-libevent")
        # As in foss-2023a. Spack would use zlib-ng, which is what NIWA's software uses
        requires("^[virtuals=zlib-api] zlib@1.2.13")
        depends_on("numactl@2.0.16")
        # InfiniBand between nodes, and XPMEM and CMA inside a node
        depends_on("ucx@1.18.1 +verbs +rc +ud +dc +dm +ib_hw_tm +mlx5_dv +rdmacm +thread_multiple")
        depends_on("ucx +xpmem +cma")
        depends_on("ucc@1.3.0")

    with when("@5.0.10"):
        requires("fabrics=ucx,ucc schedulers=tm +internal-pmix +internal-hwloc +internal-libevent")
        requires("^[virtuals=zlib-api] zlib-ng +compat")
        depends_on("numactl@2.0.19")
        depends_on("ucx@1.20.0 +verbs +rc +ud +dc +dm +ib_hw_tm +mlx5_dv +rdmacm +thread_multiple")
        depends_on("ucx +xpmem +cma")
        depends_on("ucc@1.7.0")

    @when("@5:")
    def configure_args(self):
        args = super().configure_args()
        # Open MPI 5 starts programs with PRRTE, and comes with a copy that is tested with it
        for name in ("libevent", "prrte"):
            args.append(f"--with-{name}=internal")
        return args

    @when("@:4")
    def configure_args(self):
        args = super().configure_args()
        # As on Mahuika. Without this, Open MPI could use the system's libevent
        if self.spec.satisfies("+internal-libevent"):
            args.append("--with-libevent=internal")
        if self.spec.satisfies("+internal-hwloc"):
            args.append("--disable-hwloc-pci")
        return args
