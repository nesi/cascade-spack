from spack.package import *
from spack.pkg.builtin.json_fortran import JsonFortran as BuiltinJsonFortran


class JsonFortran(BuiltinJsonFortran):
    __doc__ = BuiltinJsonFortran.__doc__

    version("9.3.1", sha256="301a8d205bc7510b21c731130c30babd552c33e3f20568ce732b5e165b1f7a86")
