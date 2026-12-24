from spack.package import *
from spack.pkg.builtin.libxc import Libxc as BuiltinLibxc


class Libxc(BuiltinLibxc):
    __doc__ = BuiltinLibxc.__doc__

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
