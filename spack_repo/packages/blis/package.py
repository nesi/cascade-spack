from spack.package import *
from spack.pkg.builtin.blis import Blis as BuiltinBlis


class Blis(BuiltinBlis):
    __doc__ = BuiltinBlis.__doc__

    version("2.0", sha256="08bbebd77914a6d1a43874ae5ec2f54fe6a77cba745f2532df28361b0f1ad1b3")
    depends_on("perl", type="build", when="@2.0")
