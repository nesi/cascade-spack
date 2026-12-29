from spack.package import *
from spack.pkg.builtin.netlib_scalapack import NetlibScalapack as BuiltinNetlibScalapack


class NetlibScalapack(BuiltinNetlibScalapack):
    __doc__ = BuiltinNetlibScalapack.__doc__

    version(
        "2.2.2",
        sha256="a2f0c9180a210bf7ffe126c9cb81099cf337da1a7120ddb4cbe4894eb7b7d022",
        url="https://github.com/Reference-ScaLAPACK/scalapack/archive/refs/tags/v2.2.2.tar.gz",
    )

    # As in foss-2023a. Without this, Spack may use the OpenBLAS below FlexiBLAS
    requires("^[virtuals=blas,lapack] flexiblas", when="@2.2.0,2.2.2 %gcc")
