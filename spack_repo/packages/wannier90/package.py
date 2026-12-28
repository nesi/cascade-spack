from spack.package import *
from spack.pkg.builtin.wannier90 import Wannier90 as BuiltinWannier90


class Wannier90(BuiltinWannier90):
    __doc__ = BuiltinWannier90.__doc__

    # "The library mode currently works ONLY in serial" (src/wannier_lib.F90). Programs such as
    # VASP call it on one MPI rank, and wait forever if it was built with MPI.
    variant("mpi", default=True, description="Build with MPI, which breaks the library")

    def edit(self, spec, prefix):
        super().edit(spec, prefix)
        if spec.satisfies("~mpi"):
            filter_file("COMMS=mpi", "", self.makefile_name, string=True)
