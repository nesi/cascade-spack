from spack.package import *
from spack.pkg.builtin.libxc import Libxc as BuiltinLibxc


class Libxc(BuiltinLibxc, CMakePackage):
    __doc__ = BuiltinLibxc.__doc__

    build_system(
        conditional("cmake", when="@7:"), conditional("autotools", when="@:6"), default="autotools"
    )

    variant(
        "fhc",
        default=True,
        when="@6.2.2",
        description="Enforce the Fermi hole curvature in meta-GGAs (VASP needs this off)",
    )

    def configure_args(self):
        args = super().configure_args()
        if self.spec.satisfies("~fhc"):
            args.append("--disable-fhc")
        return args

    def cmake_args(self):
        return [
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define("BUILD_TESTING", False),
            self.define("ENABLE_FORTRAN", True),
            self.define("DISABLE_KXC", self.spec.satisfies("~kxc ~lxc")),
            self.define("DISABLE_LXC", self.spec.satisfies("~lxc")),
        ]
