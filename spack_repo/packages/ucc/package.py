from spack.package import *
from spack.pkg.builtin.ucc import Ucc as BuiltinUcc


class Ucc(BuiltinUcc):
    __doc__ = BuiltinUcc.__doc__

    version("1.7.0", sha256="b40df0db75b8505844547574a3a7dad16c9033d7e1ca099ea8508bc57a62b454")
