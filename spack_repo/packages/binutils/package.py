from spack.package import *

# Spack looks for the build classes here, and without them it leaves out all of their options
from spack.pkg.builtin.binutils import AutotoolsBuilder  # noqa: F401
from spack.pkg.builtin.binutils import Binutils as BuiltinBinutils


class Binutils(BuiltinBinutils):
    __doc__ = BuiltinBinutils.__doc__

    version("2.45", sha256="1393f90db70c2ebd785fb434d6127f8888c559d5eeb9c006c354b203bab3473e")
