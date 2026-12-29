import os

from spack.package import *

# Files that must not go into Git: the licensed VASP tarball, and patches that contain VASP code
SOURCES = "/reannz/project/reannz40001/spack/manual_sources/vasp"

# What differs between the compilers. For GCC, this is what vasp6.py, the easyblock used on Mahuika, writes.
# For AMD's compiler (AOCC), it is VASP's own arch/makefile.include.aocc_ompi_aocl_omp. The -march flag is not
# here because Spack's compiler wrappers add it.
COMPILERS = {
    "gcc": {
        "CPP": "gcc -E -C -w -traditional-cpp",
        "FREE": "",
        "OFLAG": "",
        "FFLAGS": "-O3 -fno-math-errno -fPIC -fopenmp -fallow-argument-mismatch -std=legacy "
        "-w -ffree-line-length-none -ffpe-summary=none",
        "FFLAGS_LIB": "$(FFLAGS)",
        "CC": "gcc",
        "CFLAGS": "-O3 -fno-math-errno -fPIC -fopenmp -std=gnu17",
        "CXX": "g++",
        "CXXFLAGS": "-O3 -fno-math-errno -fPIC -fopenmp",
        "DFTD4": "-DDFTD4",
    },
    "aocc": {
        "CPP": "flang -E -ffree-form -C -w",
        "FREE": "-ffree-form -ffree-line-length-none",
        "OFLAG": "-O2",
        "FFLAGS": "-w -fno-fortran-main -Mbackslash -fPIC -fopenmp",
        "FFLAGS_LIB": "-O1 -fopenmp",
        "CC": "clang",
        "CFLAGS": "-O -fPIC -fopenmp",
        "CXX": "clang++",
        "CXXFLAGS": "-O3 -std=c++17 -fPIC -fopenmp",
        "DFTD4": "",
    },
}

NVHPC_BUILDS = {
    ("23.7", "x86_64_v4"): {"GPU": "cc90,cuda12.2", "CPU": "-tp icelake"},
    ("25.3", "x86_64_v4"): {"GPU": "cc90,cc100,cuda12.8", "CPU": "-tp sapphirerapids"},
    ("25.3", "zen3"): {"GPU": "cc80,cuda12.8", "CPU": "-tp zen3"},
}

# What differs between the versions
VERSIONS = {
    "6.5.1": {"CPP_OPTIONS": "-DMPI_INPLACE -Dlibvaspml -DVASPML_USE_CBLAS", "OBJECTS": ""},
    "6.4.2": {"CPP_OPTIONS": "", "OBJECTS": "fftmpiw.o fftmpi_map.o fftw3d.o fft3dlib.o"},
}

MAKEFILE_INCLUDE = r"""# Precompiler options
CPP_OPTIONS = -DHOST=\"Linux\" \
              -DMPI -DMPI_BLOCK=8000 -DCACHE_SIZE=4000 \
              -Duse_collective \
              -DscaLAPACK \
              -Davoidalloc \
              -Dvasp6 \
              -Dtbdyn \
              -Duse_bse_te \
              -Dfock_dblbuf \
              -D_OPENMP \
              -Dsol_compat \
              -Dlibbeef \
              -DVASP_HDF5 \
              -DVASP2WANNIER90 \
              -DUSELIBXC \
              @DFTD4@ @CPP_OPTIONS@

CPP         = @CPP@ $*$(FUFFIX) >$*$(SUFFIX) $(CPP_OPTIONS)
FC          = mpif90
FCL         = mpif90

FREE        = @FREE@
OFLAG       = @OFLAG@
FFLAGS      = @FFLAGS@
DEBUG       = -O0
OBJECTS     = @OBJECTS@
INCS        = @INCS@

# LINK is added to the link line, which needs the OpenMP flag in FFLAGS
LINK        = $(FFLAGS)

# For what used to be vasp.5.lib
CPP_LIB     = $(CPP)
FC_LIB      = $(FC)
CC_LIB      = @CC@
CFLAGS_LIB  = @CFLAGS@
FFLAGS_LIB  = @FFLAGS_LIB@
FREE_LIB    = $(FREE)
OBJECTS_LIB = linpack_double.o

# For the parser library
CXX_PARS    = @CXX@
LLIBS       = -lstdc++ @LLIBS@

# For VASP-ML
CXX_ML      = mpicxx
CXXFLAGS_ML = @CXXFLAGS@
INCLUDE_ML  = @INCLUDE_ML@
"""

MAKEFILE_INCLUDE_NVHPC = r"""
NVROOT       = @NVROOT@
MKLROOT      = @MKLROOT@
VASP_TARGET_CPU = @CPU@

MKLLIBS      = -L$(MKLROOT)/lib/intel64 -lmkl_intel_lp64 -lmkl_pgi_thread -lmkl_core -pgf90libs -mp -lpthread -lm -ldl
LLIBS_MKL    = @SCALAPACK@ $(MKLLIBS)

CPP_OPTIONS += -DVASP_HDF5 -DVASP2WANNIER90 -Duse_bse_te
LLIBS       += @LLIBS@
LLIBS       += -Wl,-rpath,$(QD)/lib
INCS        += @INCS@

CPP_OPTIONS += -Dlibvaspml -DVASPML_USE_CBLAS -DVASPML_USE_MKL
CXX_ML       = mpicxx -mp
CXXFLAGS_ML  = -O3 -std=c++17
INCLUDE_ML   = -I$(MKLROOT)/include
"""


class Vasp(MakefilePackage):
    """The Vienna Ab initio Simulation Package (VASP) is a computer program for atomic scale
    materials modelling, e.g. electronic structure calculations and quantum-mechanical molecular
    dynamics, from first principles.

    CPU build with the VTST tools, VASPsol (VASPsol++ in 6.5.1), HDF5, Wannier90, libxc, DFT-D4 and BEEF,
    following VASP-6.5.1-foss-2023a.eb and VASP-6.4.2-foss-2023a.eb on Mahuika.

    With the NVIDIA HPC SDK (nvhpc), it is a build for NVIDIA GPUs with the VTST tools, HDF5 and Wannier90, following
    VASP-6.5.1-nvofbf-2023b.eb on Mahuika. VASPsol, libxc, DFT-D4 and BEEF don't work on GPUs. Use one MPI rank per GPU.
    With target=x86_64_v4 it is for the H200 and B200 nodes, and with target=zen3 for the A100 nodes.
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
    version(
        "6.4.2",
        sha256="b704637f7384673f91adfbc803edc5cc7fe736d9623453461f7cdc29b123410e",
        no_cache=True,
    )

    # 6.5.1: VTST 213 and VASPsol++
    resource(
        name="vtst",
        url=f"file://{SOURCES}/vtstcode-213.tgz",
        sha256="9c8403adee78af303611edadd6f925e9031ab157ccd133850b374046b2f07c73",
        placement={"vtstcode6.5.1": "vtst"},
        when="@6.5.1",
    )
    resource(
        name="vtst-patch",
        url=f"file://{SOURCES}/VASP_6.5.1_VTST_213.patch",
        sha256="b68b96c1a1af1b0969240b5af095183d0a99ea8d73f492350f60f48081d87cb5",
        expand=False,
        placement="vtst-patch",
        no_cache=True,
        when="@6.5.1",
    )
    resource(
        name="vaspsol-patch",
        url=f"file://{SOURCES}/vaspsol++-vtst-vasp_6.5.1.for_foss.patch",
        sha256="0fe23261666c7568431543a3350744511cc84a719ba8315dc6a519887e99d28a",
        expand=False,
        placement="vaspsol-patch",
        no_cache=True,
        when="@6.5.1",
    )

    # 6.4.2: VTST 197 and VASPsol 1.0
    resource(
        name="vtst-197",
        url=f"file://{SOURCES}/vtstcode-197.tgz",
        sha256="2017f5129a10e48ef2d928932eb48156dde7b8a9a26e6d0f5c086eae3ee0cb5a",
        placement={"vtstcode6.4": "vtst"},
        when="@6.4.2",
    )
    resource(
        name="vtst-197-patch",
        url=f"file://{SOURCES}/VASP_6.4_VTST_6.patch",
        sha256="4ab75345a5210626eb0367ff108e3b692695a264362987779fd775250888e021",
        expand=False,
        placement="vtst-patch",
        no_cache=True,
        when="@6.4.2",
    )
    resource(
        name="vtst-197-pyamff-patch",
        url=f"file://{SOURCES}/VASP_6.4_VTST_6_pyamff.patch",
        sha256="fbb2cca9e81ecc1a470e2533c349d36aa68136ffbfbfbcb41067503076cbafc1",
        expand=False,
        placement="pyamff-patch",
        no_cache=True,
        when="@6.4.2",
    )
    resource(
        name="vaspsol-1.0",
        url="https://github.com/henniggroup/VASPsol/archive/refs/tags/V1.0.tar.gz",
        sha256="77f9934c4db433d574d6b317fc73d0d3628e4a6b8b58e7eb7fabc22225e90c26",
        placement={"src": "vaspsol"},
        when="@6.4.2",
    )
    resource(
        name="vaspsol-1.0-patch",
        url=f"file://{SOURCES}/VASPsol_VASP630.patch",
        sha256="984482091b0013ab758e10a35edb938b7ced57b110b33c8b925766b133ce911c",
        expand=False,
        placement="vaspsol-patch",
        no_cache=True,
        when="@6.4.2",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("rsync", type="build")

    depends_on("mpi", type=("build", "link", "run"))
    depends_on("blas")
    depends_on("lapack")
    depends_on("scalapack")
    depends_on("fftw-api@3")
    depends_on("hdf5@1.14.3 +fortran +hl +mpi")
    # VASP calls the Wannier90 library, which only works without MPI
    depends_on("wannier90@3.1.0 ~shared ~mpi")

    requires("%gcc@12.3.0", "%aocc", "%nvhpc@23.7", "%nvhpc@25.3", policy="one_of")

    with when("%gcc"):
        depends_on("foss@2023a", type="run")
        # Everything uses FlexiBLAS for BLAS and LAPACK, not the OpenBLAS below it
        requires("^[virtuals=blas,lapack] flexiblas")
        depends_on("hdf5 +cxx +szip")
        # with libxc 6, VASP stops at meta-GGAs such as SCAN unless fhc is off
        depends_on("libxc@6.2.2 +kxc +lxc ~fhc")
        depends_on("libbeef@0.1.1-r16")
        # AMD's compilers AOCC 4.0.0 and 5.0.0 build a DFT-D4 that gives wrong results, so it is left out with them
        depends_on("dftd4@3.7.0", when="@6.5.1")
        depends_on("dftd4@3.5.0", when="@6.4.2")
        depends_on("multicharge@0.3.0")
        depends_on("mctc-lib@0.5.1")

    # AMD's libraries (AOCL). Fortran modules only work with the compiler that made them, so everything that has
    # them must be built with AOCC too
    with when("%aocc"):
        depends_on("amdblis +cblas threads=openmp %aocc")
        depends_on("amdlibflame threads=openmp %aocc")
        depends_on("amdscalapack %aocc")
        depends_on("amdfftw +openmp %aocc")
        requires("^[virtuals=blas] amdblis")
        requires("^[virtuals=lapack] amdlibflame")
        requires("^[virtuals=scalapack] amdscalapack")
        requires("^[virtuals=fftw-api] amdfftw")
        depends_on("openmpi %aocc")
        depends_on("hdf5 +cxx +szip %aocc")
        depends_on("wannier90 %aocc")
        depends_on("libxc@6.2.2 +kxc +lxc ~fhc %aocc")
        depends_on("libbeef@0.1.1-r16")

    with when("%nvhpc"):
        requires("@6.5.1")
        requires("target=x86_64_v4", "target=zen3", policy="one_of")
        requires("%nvhpc@25.3", when="target=zen3")
        depends_on("openmpi@4 +cuda")
        depends_on("intel-oneapi-mkl@2023.2.0 %gcc@11.5.0")
        depends_on("intel-oneapi-tbb@2022.0.0 %gcc@11.5.0")
        depends_on("netlib-scalapack@2.2.0 ~shared +pic %nvhpc")
        depends_on("hdf5 %nvhpc")
        depends_on("wannier90 %nvhpc")
        requires("^[virtuals=blas,lapack,fftw-api] intel-oneapi-mkl")
        requires("^[virtuals=scalapack] netlib-scalapack")
        requires("^[virtuals=tbb] intel-oneapi-tbb")

    sanity_check_is_file = ["bin/vasp_std", "bin/vasp_gam", "bin/vasp_ncl"]

    @property
    def nvhpc_root(self):
        return ancestor(self.spec["openmpi"].prefix, 4)

    def patch(self):
        apply = which("patch", required=True)
        if self.spec.satisfies("@6.4.2"):
            apply("-p0", "-i", "vtst-patch/VASP_6.4_VTST_6.patch")
            apply("-p0", "-i", "pyamff-patch/VASP_6.4_VTST_6_pyamff.patch")
            install_tree("vtst", "src")
            install("vaspsol/solvation.F", "src")
            apply("-p0", "-d", "src", "-i", "../vaspsol-patch/VASPsol_VASP630.patch")
            return
        apply("-p1", "-i", "vtst-patch/VASP_6.5.1_VTST_213.patch")
        # the VASPsol++ patch changes files that VTST replaces, so it goes on after VTST
        install_tree("vtst", "src")
        apply("-p1", "-i", "vaspsol-patch/vaspsol++-vtst-vasp_6.5.1.for_foss.patch")
        if self.spec.satisfies("%aocc"):
            # AMD's compiler gets the size of the empty array [COMPLEX(q)::] wrong, and linear solvation (ISOL = 1)
            # then crashes. A named array of size 0 works
            solvation = join_path("src", "solvation.F")
            filter_file("[COMPLEX(q)::]", "no_w", solvation, string=True)
            declared = "n_sol(:), n_b(:), n_ion(:)"
            filter_file(declared, declared + ", no_w(0)", solvation, string=True)

    @when("%nvhpc")
    def patch(self):
        apply = which("patch", required=True)
        apply("-p1", "-i", "vtst-patch/VASP_6.5.1_VTST_213.patch")
        install_tree("vtst", "src")

    def edit(self, spec, prefix):
        incs = []
        llibs = [
            spec["scalapack"].libs.ld_flags,
            spec["lapack"].libs.ld_flags,
            spec["blas"].libs.ld_flags,
            find_libraries("libbeef", spec["libbeef"].prefix, shared=False, recursive=True)[0],
        ]
        packages = [
            ("fftw-api", "-lfftw3 -lfftw3_omp"),
            ("hdf5", "-lhdf5_fortran"),
            ("wannier90", "-lwannier"),
            ("libxc", "-lxcf03 -lxc"),
        ]
        if spec.satisfies("%gcc"):
            packages += [("dftd4", "-ldftd4"), ("multicharge", ""), ("mctc-lib", "-lmctc-lib")]
        for name, libs in packages:
            root = spec[name].prefix
            llibs += [f"-L{d}" for d in (root.lib64, root.lib) if os.path.isdir(d)]
            llibs.append(libs)
            # some packages keep their Fortran modules in a subfolder of include
            incs.append(f"-I{root.include}")
            incs += sorted({f"-I{os.path.dirname(m)}" for m in find(root.include, "*.mod")})

        makefile = MAKEFILE_INCLUDE.replace("@INCS@", " ".join(dict.fromkeys(incs)))
        makefile = makefile.replace("@LLIBS@", " ".join(filter(None, llibs)))
        cblas = find(spec["blas"].prefix.include, "cblas.h")[0]
        makefile = makefile.replace("@INCLUDE_ML@", f"-I{os.path.dirname(cblas)}")
        for name, value in (COMPILERS[spec.compiler.name] | VERSIONS[str(spec.version)]).items():
            makefile = makefile.replace(f"@{name}@", value)
        with open("makefile.include", "w") as f:
            f.write(makefile)

    @when("%nvhpc")
    def edit(self, spec, prefix):
        options = NVHPC_BUILDS[(str(spec.compiler.version), str(spec.target))]
        values = {
            "NVROOT": self.nvhpc_root,
            "CPU": options["CPU"],
            "MKLROOT": spec["intel-oneapi-mkl"].package.component_prefix,
            "SCALAPACK": spec["netlib-scalapack"].libs.ld_flags,
            "LLIBS": f"-L{spec['hdf5'].prefix.lib} -lhdf5_fortran -L{spec['wannier90'].prefix.lib} -lwannier",
            "INCS": f"-I{spec['hdf5'].prefix.include}",
        }
        added = MAKEFILE_INCLUDE_NVHPC
        for name, value in values.items():
            added = added.replace(f"@{name}@", str(value))
        copy(join_path("arch", "makefile.include.nvhpc_ompi_mkl_omp_acc"), "makefile.include")
        filter_file(r"-gpu=cc\S+", f"-gpu={options['GPU']}", "makefile.include")
        with open("makefile.include", "a") as f:
            f.write(added)

    @run_after("edit", when="%aocc")
    def adjust_makefile_for_aocc(self):
        if self.spec.satisfies("%aocc@5:"):
            # With this option, AOCC 5 and newer leave the main program out when they link VASP
            filter_file(" -fno-fortran-main", "", "makefile.include", string=True)
        if self.spec.satisfies("%aocc@6:"):
            # AOCC 6 no longer has these two options, and doesn't need them
            filter_file(" -ffree-line-length-none", "", "makefile.include", string=True)
            filter_file("-ffree-form -C -w", "-ffree-form -w", "makefile.include", string=True)
        # VASP's makefiles for AOCC compile these files with -O1. In 6.5.1 it is a workaround for AOCC 4.0 and newer
        files = {"6.5.1": "symlib.o", "6.4.2": "fftw3d.o fftmpi.o fftmpiw.o"}
        with open("makefile.include", "a") as f:
            f.write(f"\n# Files compiled with -O1\nOBJECTS_O1 += {files[str(self.spec.version)]}\n")

    def build(self, spec, prefix):
        make("DEPS=1", "all")

    def install(self, spec, prefix):
        install_tree("bin", prefix.bin)
        install("makefile.include", prefix)

    @when("%nvhpc")
    def setup_run_environment(self, env):
        env.set("NO_STOP_MESSAGE", "1")
        if self.spec.satisfies("%nvhpc@23.7"):
            env.append_path("LD_LIBRARY_PATH", join_path(self.nvhpc_root, "cuda", "12.2", "lib64"))

    @property
    def download_instr(self):
        return f"VASP is licensed. Put vasp.{self.version}.tgz, the VTST code and the patches in {SOURCES}"
