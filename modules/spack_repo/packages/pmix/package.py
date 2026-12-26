from spack.package import *
from spack.pkg.builtin.pmix import Pmix as BuiltinPmix


class Pmix(BuiltinPmix):
    __doc__ = BuiltinPmix.__doc__

    # As in foss-2023a. Spack would use zlib-ng, which is what NIWA's software uses
    requires("^[virtuals=zlib-api] zlib@1.2.13", when="@4.2.2")
