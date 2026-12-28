from spack.package import *
from spack.pkg.builtin.gcc import Gcc as BuiltinGcc


class Gcc(BuiltinGcc):
    __doc__ = BuiltinGcc.__doc__

    version("15.2.0", sha256="438fd996826b0c82485a29da03a72d71d6e3541a83ec702df4271f6fe025d24e")
