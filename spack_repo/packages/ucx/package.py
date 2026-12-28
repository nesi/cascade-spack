from spack.package import *
from spack.pkg.builtin.ucx import Ucx as BuiltinUcx


class Ucx(BuiltinUcx):
    __doc__ = BuiltinUcx.__doc__

    version("1.20.0", sha256="7c8a6093cada179aa1d851b83625e3b25ed5658966e309de5118c27a038c7ef9")
    version("1.18.1", sha256="8018dd75f11b5e8d6e57dcdb5b798d2c1f000982c353efde1f3170025c6c3b4c")

    def configure_args(self):
        # UCX 1.18 has a new name for this option
        return [a.replace("mlx5-dv", "mlx5") for a in super().configure_args()]
