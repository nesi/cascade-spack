from spack.package import *

NOT_NEEDED = ("BUILD_TEST", "USE_CCACHE", "USE_CUDA", "USE_MPI", "USE_NNPACK", "USE_ROCM", "USE_VALGRIND", "USE_XPU")


class PyTorch(PythonPackage):
    """PyTorch for CPUs, with its C++ library LibTorch. The maths library is that of foss 2023a (OpenBLAS),
    Intel's MKL, or AMD's AOCL."""

    homepage = "https://pytorch.org"
    url = "https://github.com/pytorch/pytorch/releases/download/v2.12.1/pytorch-v2.12.1.tar.gz"
    import_modules = ["torch"]

    version("2.12.1", sha256="757145cfd55c7c8c01f58c959f76230641cc67fdd1d8b6a130f93ad1bc116f5f")

    variant("maths", default="mkl", values=("mkl", "aocl", "foss"), description="Maths library")

    requires("%gcc@12.3.0")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("python@3.10:3.13", type=("build", "link", "run"))
    with default_args(type="build"):
        depends_on("cmake@3.27:")
        depends_on("ninja")
        depends_on("py-packaging")
        depends_on("py-requests")
        depends_on("py-six")
        depends_on("py-wheel")
    with default_args(type=("build", "run")):
        depends_on("py-numpy@2.1:")
        depends_on("py-pyyaml")
        depends_on("py-setuptools@69.2:81")
        depends_on("py-typing-extensions@4.10:")
    with default_args(type="run"):
        depends_on("py-filelock")
        depends_on("py-fsspec@0.8.5:")
        depends_on("py-jinja2")
        depends_on("py-networkx@2.5.1:")
        depends_on("py-sympy@1.13.3:")

    with when("maths=foss"):
        depends_on("openblas@0.3.23 threads=openmp %gcc@12.3.0")
        requires("^[virtuals=blas,lapack] openblas")

    with when("maths=mkl"):
        depends_on("intel-oneapi-mkl@2023.2.0")
        requires("^[virtuals=blas,lapack] intel-oneapi-mkl")

    with when("maths=aocl"):
        depends_on("amdblis@5.0 +cblas threads=openmp cflags=-DAOCL_DYNAMIC %gcc@12.3.0")
        depends_on("amdlibflame@5.0 threads=openmp %gcc@12.3.0")
        requires("^[virtuals=blas] amdblis")
        requires("^[virtuals=lapack] amdlibflame")

    def patch(self):
        filter_file("setuptools.command.bdist_wheel", "wheel.bdist_wheel", "setup.py", string=True)
        filter_file(
            r"^  INTEL_MKL_DIR$",
            "  INTEL_MKL_DIR\n  BLAS_LIBRARIES\n  LAPACK_lapack_LIBRARY",
            "cmake/EnvVarForwarding.cmake",
        )

    def setup_build_environment(self, env):
        spec = self.spec
        env.set("PYTORCH_BUILD_VERSION", str(self.version))
        env.set("PYTORCH_BUILD_NUMBER", "0")
        env.set("MAX_JOBS", str(make_jobs))
        for option in NOT_NEEDED:
            env.set(option, "0")
        if spec.satisfies("maths=foss"):
            env.set("BLAS", "OpenBLAS")
            env.set("OpenBLAS_HOME", spec["openblas"].prefix)
        elif spec.satisfies("maths=mkl"):
            env.set("BLAS", "MKL")
            env.set("INTEL_MKL_DIR", spec["intel-oneapi-mkl"].package.component_prefix)
        else:
            env.set("BLAS", "Generic")
            env.set("BLAS_LIBRARIES", join_path(spec["amdblis"].prefix.lib, "libblis-mt.so"))
            env.set("LAPACK_lapack_LIBRARY", join_path(spec["amdlibflame"].prefix.lib, "libflame.so"))

    @run_after("install", when="maths=mkl")
    def match_mkl_settings(self):
        filter_file(
            r"^find_package\(MKL QUIET\)$",
            "set(MKL_INTERFACE lp64)\nset(MKL_THREADING gnu_thread)\nfind_package(MKL QUIET)",
            join_path(python_platlib, "torch", "share", "cmake", "Caffe2", "public", "mkl.cmake"),
        )
