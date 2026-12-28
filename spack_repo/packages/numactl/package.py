from spack.package import *
from spack.pkg.builtin.numactl import Numactl as BuiltinNumactl


class Numactl(BuiltinNumactl):
    __doc__ = BuiltinNumactl.__doc__

    version("2.0.19", sha256="8b84ffdebfa0d730fb2fc71bb7ec96bb2d38bf76fb67246fde416a68e04125e4")
