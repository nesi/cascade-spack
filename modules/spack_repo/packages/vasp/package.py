import os

from spack.package import *

# Files that must not go into Git: the licensed VASP tarball, and patches that contain VASP code
SOURCES = "/reannz/project/reannz40001/spack_environments/modules/manual_sources/vasp"

# What vasp6.py, the easyblock used on Mahuika, writes for a CPU build. The -march flag is not
# here because Spack's compiler wrappers add it.
MAKEFILE_INCLUDE = r"""# Precompiler options
CPP_OPTIONS = -DHOST=\"Linux\" \
              -DMPI -DMPI_INPLACE -DMPI_BLOCK=8000 -DCACHE_SIZE=4000 \
              -Duse_collective \
              -DscaLAPACK \
              -Davoidalloc \
              -Dvasp6 \
              -Dtbdyn \
              -Duse_bse_te \
              -Dfock_dblbuf \
              -D_OPENMP \
              -Dlibvaspml -DVASPML_USE_CBLAS \
              -Dsol_compat \
              -Dlibbeef \
              -DVASP_HDF5 \
              -DVASP2WANNIER90 \
              -DUSELIBXC \
              -DDFTD4

CPP         = gcc -E -C -w -traditional-cpp $*$(FUFFIX) >$*$(SUFFIX) $(CPP_OPTIONS)
FC          = mpif90
FCL         = mpif90

FREE        =
OFLAG       =
FFLAGS      = -O3 -fno-math-errno -fPIC -fopenmp -fallow-argument-mismatch -std=legacy \
              -w -ffree-line-length-none -ffpe-summary=none
DEBUG       = -O0
INCS        = @INCS@

# LINK is added to the link line, which needs the OpenMP flag in FFLAGS
LINK        = $(FFLAGS)

# For what used to be vasp.5.lib
CPP_LIB     = $(CPP)
FC_LIB      = $(FC)
CC_LIB      = gcc
CFLAGS_LIB  = -O3 -fno-math-errno -fPIC -fopenmp -std=gnu17
FFLAGS_LIB  = $(FFLAGS)
FREE_LIB    = $(FREE)
OBJECTS_LIB = linpack_double.o

# For the parser library
CXX_PARS    = g++
LLIBS       = -lstdc++ @LLIBS@

# For VASP-ML
CXX_ML      = mpicxx
CXXFLAGS_ML = -O3 -fno-math-errno -fPIC -fopenmp
INCLUDE_ML  = @INCLUDE_ML@
"""


class Vasp(MakefilePackage):
    """The Vienna Ab initio Simulation Package (VASP) is a computer program for atomic scale
    materials modelling, e.g. electronic structure calculations and quantum-mechanical molecular
    dynamics, from first principles.

    CPU build with the VTST tools, VASPsol++, vaspml, HDF5, Wannier90, libxc, DFT-D4 and BEEF,
    following VASP-6.5.1-foss-2023a.eb on Mahuika.
    """

    homepage = "https://www.vasp.at"
    url = f"file://{SOURCES}/vasp.6.5.1.tgz"
    manual_download = True

    # no_cache: VASP is licensed, so do not leave a copy in the shared source_cache
    version(
        "6.5.1",
        sha256="a53fd9dd2a66472a4aa30074dbda44634fc663ea2628377fc01d870e37136f61",
        no_cache=True,
    )

    resource(
        name="vtst",
        url=f"file://{SOURCES}/vtstcode-213.tgz",
        sha256="9c8403adee78af303611edadd6f925e9031ab157ccd133850b374046b2f07c73",
        placement={"vtstcode6.5.1": "vtst"},
    )
    resource(
        name="vtst-patch",
        url=f"file://{SOURCES}/VASP_6.5.1_VTST_213.patch",
        sha256="b68b96c1a1af1b0969240b5af095183d0a99ea8d73f492350f60f48081d87cb5",
        expand=False,
        placement="vtst-patch",
        no_cache=True,
    )
    resource(
        name="vaspsol-patch",
        url=f"file://{SOURCES}/vaspsol++-vtst-vasp_6.5.1.for_foss.patch",
        sha256="0fe23261666c7568431543a3350744511cc84a719ba8315dc6a519887e99d28a",
        expand=False,
        placement="vaspsol-patch",
        no_cache=True,
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("rsync", type="build")

    # The versions and options of foss-2023a and VASP-6.5.1-foss-2023a.eb on Mahuika
    depends_on("mpi", type=("build", "link", "run"))
    depends_on("scalapack")
    depends_on("netlib-scalapack@2.2.0")
    # Everything uses FlexiBLAS for BLAS and LAPACK, not the OpenBLAS below it
    depends_on("flexiblas@3.3.1")
    requires("^[virtuals=blas,lapack] flexiblas")
    depends_on("fftw@3.3.10 +mpi +openmp precision=float,double,long_double")
    depends_on("hdf5@1.14.3 +cxx +fortran +hl +mpi +szip")
    # VASP calls the Wannier90 library, which only works without MPI
    depends_on("wannier90@3.1.0 ~shared ~mpi")
    # with libxc 6, VASP stops at meta-GGAs such as SCAN unless fhc is off
    depends_on("libxc@6.2.2 +kxc +lxc ~fhc")
    depends_on("dftd4@3.7.0")
    depends_on("multicharge@0.3.0")
    depends_on("mctc-lib@0.5.1")
    depends_on("libbeef@0.1.1-r16")
    # The EasyBuild module loads this too, but VASP does not use it
    depends_on("json-fortran@9.3.1", type="run")

    requires("%gcc@12.3.0")

    sanity_check_is_file = ["bin/vasp_std", "bin/vasp_gam", "bin/vasp_ncl"]

    def patch(self):
        apply = which("patch", required=True)
        apply("-p1", "-i", "vtst-patch/VASP_6.5.1_VTST_213.patch")
        # the VASPsol++ patch changes files that VTST replaces, so it goes on after VTST
        install_tree("vtst", "src")
        apply("-p1", "-i", "vaspsol-patch/vaspsol++-vtst-vasp_6.5.1.for_foss.patch")

    def edit(self, spec, prefix):
        incs = []
        llibs = [
            spec["scalapack"].libs.ld_flags,
            spec["flexiblas"].libs.ld_flags,
            find_libraries("libbeef", spec["libbeef"].prefix, shared=False, recursive=True)[0],
        ]
        for name, libs in [
            ("fftw", "-lfftw3 -lfftw3_omp"),
            ("hdf5", "-lhdf5_fortran"),
            ("wannier90", "-lwannier"),
            ("libxc", "-lxcf03 -lxc"),
            ("dftd4", "-ldftd4"),
            ("multicharge", ""),
            ("mctc-lib", "-lmctc-lib"),
        ]:
            root = spec[name].prefix
            llibs += [f"-L{d}" for d in (root.lib64, root.lib) if os.path.isdir(d)]
            llibs.append(libs)
            # some packages keep their Fortran modules in a subfolder of include
            incs.append(f"-I{root.include}")
            incs += sorted({f"-I{os.path.dirname(m)}" for m in find(root.include, "*.mod")})

        makefile = MAKEFILE_INCLUDE.replace("@INCS@", " ".join(dict.fromkeys(incs)))
        makefile = makefile.replace("@LLIBS@", " ".join(filter(None, llibs)))
        makefile = makefile.replace("@INCLUDE_ML@", spec["flexiblas"].headers.include_flags)
        with open("makefile.include", "w") as f:
            f.write(makefile)

    def build(self, spec, prefix):
        make("DEPS=1", "all")

    def install(self, spec, prefix):
        install_tree("bin", prefix.bin)
        install("makefile.include", prefix)

    def setup_run_environment(self, env):
        # Open MPI was built with a newer UCX, its network library, than the compute nodes have. It works
        # there, but UCX would print two warnings for every MPI rank. This still shows errors
        env.set("UCX_LOG_LEVEL", "error")

    @property
    def download_instr(self):
        return f"VASP is licensed. Put vasp.{self.version}.tgz, vtstcode-213.tgz and the patches in {SOURCES}"
