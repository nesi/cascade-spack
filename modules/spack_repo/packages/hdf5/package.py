from spack.package import *
from spack.pkg.builtin.hdf5 import Hdf5 as BuiltinHdf5


class Hdf5(BuiltinHdf5):
    __doc__ = BuiltinHdf5.__doc__

    # As in foss-2023a. Spack would use zlib-ng, which is what NIWA's software uses
    requires("^[virtuals=zlib-api] zlib@1.2.13", when="@1.14.3")
