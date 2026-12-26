from spack.package import *
from spack.pkg.builtin.openmpi import Openmpi as BuiltinOpenmpi


class Openmpi(BuiltinOpenmpi):
    __doc__ = BuiltinOpenmpi.__doc__

    # As in foss-2023a. Spack would use zlib-ng, which is what NIWA's software uses
    requires("^[virtuals=zlib-api] zlib@1.2.13", when="@4.1.5")
