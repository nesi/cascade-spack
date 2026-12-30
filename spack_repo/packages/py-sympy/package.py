from spack.package import *
from spack.pkg.builtin.py_sympy import PySympy as BuiltinPySympy


class PySympy(BuiltinPySympy):
    version("1.13.3", sha256="b27fd2c6530e0ab39e275fc9b683895367e51d5da91baa8d3d64db2565fec4d9")
