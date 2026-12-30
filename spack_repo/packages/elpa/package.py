from spack.package import *
from spack.pkg.builtin.elpa import Elpa as BuiltinElpa


class Elpa(BuiltinElpa):
    __doc__ = BuiltinElpa.__doc__

    parallel = True
