from spack.package import *
from spack.pkg.builtin.hdf5 import Hdf5 as BuiltinHdf5
from spack.spec import Spec


class Hdf5(BuiltinHdf5):
    __doc__ = BuiltinHdf5.__doc__

    # HDF5 up to 1.14.3 makes its compression buffer too small for zlib-ng+new_strategies, so
    # the builtin recipe refuses that zlib-ng. It is the one Open MPI 4.1.5 was built with, so
    # fix 1.14.3 (https://github.com/HDFGroup/hdf5/pull/4147) and keep the rule for older ones.
    patch("deflate-buffer-size.patch", when="@1.14.3")
    depends_on("zlib-ng~new_strategies", when="@:1.14.2 ^[virtuals=zlib-api] zlib-ng")


Hdf5.dependencies.pop(
    Spec("@:1.14.3,develop-1.8:develop-1.12 ^[virtuals=zlib-api] zlib-ng"), None
)
