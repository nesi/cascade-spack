from spack.package import *

# Spack looks for the build classes here, and without them it runs make with no options
from spack.pkg.builtin.openblas import CMakeBuilder, MakefileBuilder  # noqa: F401
from spack.pkg.builtin.openblas import Openblas as BuiltinOpenblas

EASYCONFIGS = (
    "https://raw.githubusercontent.com/easybuilders/easybuild-easyconfigs"
    "/easybuild-easyconfigs-v4.9.4/easybuild/easyconfigs/o/OpenBLAS"
)


class Openblas(BuiltinOpenblas):
    __doc__ = BuiltinOpenblas.__doc__

    version("0.3.32", sha256="f8a1138e01fddca9e4c29f9684fd570ba39dedc9ca76055e1425d5d4b1a4a766")

    # The patches in OpenBLAS-0.3.23-GCC-12.3.0.eb that change the library on AMD CPUs
    patch(
        f"{EASYCONFIGS}/OpenBLAS-0.3.20_use-xASUM-microkernels-on-new-intel-cpus.patch",
        sha256="1dbd0f9473963dbdd9131611b455d8a801f1e995eae82896186d3d3ffe6d5f03",
        when="@0.3.23",
    )
    patch(
        f"{EASYCONFIGS}/OpenBLAS-0.3.21_fix-order-vectorization.patch",
        sha256="08af834e5d60441fd35c128758ed9c092ba6887c829e0471ecd489079539047d",
        when="@0.3.23,0.3.32",
    )
    patch(
        f"{EASYCONFIGS}/OpenBLAS-0.3.23_fix-tests-hang.patch",
        sha256="9de1fdee6edf3b2bb55e4639fdd92d2877b5f0ac880f7df2cfea47ecebf16609",
        when="@0.3.23",
    )
