from spack.package import *


class Flexiblas(CMakePackage):
    """A BLAS and LAPACK wrapper library with runtime exchangeable backends.

    Set up like FlexiBLAS 3.3.1 in the EasyBuild foss-2023a toolchain: OpenBLAS is the default
    backend, BLIS the alternative (export FLEXIBLAS=BLIS), and LAPACKE comes from reference
    LAPACK because FlexiBLAS 3.3.1 does not have it.
    """

    homepage = "https://www.mpi-magdeburg.mpg.de/projects/flexiblas"
    url = "https://github.com/mpimd-csc/flexiblas/archive/refs/tags/v3.3.1.tar.gz"

    license("LGPL-3.0-or-later")

    version(
        "3.5.0",
        sha256="4f135fd3d4d844f221624b13734acd0d221a4347a19fa78604a6cbcaa3f477ea",
        url="https://gitlab.mpi-magdeburg.mpg.de/api/v4/projects/386/packages/generic/flexiblas-source/v3.5.0/"
        "flexiblas-3.5.0.tar.gz",
    )
    version("3.3.1", sha256="1f1d2f6978d3aa9dd9f20551ce17de046793a429526a15ff80ec62d13f8ce379")

    resource(
        name="lapack",
        url="https://github.com/Reference-LAPACK/lapack/archive/v3.11.0.tar.gz",
        sha256="4b9ba79bfd4921ca820e83979db76ab3363155709444a787979e81c22285ffa9",
        placement="lapack",
        when="@3.3.1",
    )
    resource(
        name="lapack",
        url="https://github.com/Reference-LAPACK/lapack/archive/v3.12.1.tar.gz",
        sha256="2ca6407a001a474d4d4d35f3a61550156050c48016d949f0da0529c0aa052422",
        placement="lapack",
        when="@3.5.0",
    )

    provides("blas")
    provides("lapack")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.14:", type="build")
    with when("@3.3.1"):
        depends_on("openblas@0.3.23 threads=openmp")
        depends_on("blis@0.9.0 threads=openmp +cblas")
    with when("@3.5.0"):
        depends_on("openblas@0.3.32 threads=openmp")
        depends_on("blis@2.0 threads=openmp +cblas")

    @when("@3.5.0")
    def patch(self):
        # As in EasyBuild. FlexiBLAS does not have the functions that this option needs
        filter_file(
            r"(option\(BUILD_INDEX64_EXT_API .*) ON\)", r"\1 OFF)", join_path("lapack", "CMakeLists.txt")
        )

    def cmake_args(self):
        openblas, blis = self.spec["openblas"].prefix, self.spec["blis"].prefix
        return [
            self.define("SYSCONFDIR", self.prefix.etc),
            self.define("BLAS_AUTO_DETECT", False),
            self.define("FLEXIBLAS_DEFAULT", "OpenBLAS"),
            self.define("EXTRA", ["OpenBLAS", "BLIS"]),
            self.define("OpenBLAS_LIBRARY", find_libraries("libopenblas", openblas.lib)),
            self.define("BLIS_LIBRARY", find_libraries("libblis", blis.lib)),
            self.define("EXAMPLES", False),
            self.define("TESTS", self.run_tests),
        ]

    @run_after("install")
    def install_lapacke(self):
        flexiblas = self.libs
        with working_dir("spack-build-lapacke", create=True):
            cmake(
                join_path(self.stage.source_path, "lapack"),
                *self.builder.std_cmake_args,
                self.define("BUILD_SHARED_LIBS", True),
                self.define("BUILD_DEPRECATED", True),
                self.define("LAPACKE", True),
                self.define("USE_OPTIMIZED_BLAS", True),
                self.define("USE_OPTIMIZED_LAPACK", True),
                self.define("BLAS_LIBRARIES", flexiblas),
                self.define("LAPACK_LIBRARIES", flexiblas),
                self.define("CMAKE_INSTALL_INCLUDEDIR", "include/flexiblas"),
            )
            make()
            make("install")

    @property
    def libs(self):
        return find_libraries("libflexiblas", self.prefix, recursive=True)

    @property
    def headers(self):
        headers = find_headers("cblas", self.prefix.include.flexiblas)
        headers.directories = [self.prefix.include.flexiblas]
        return headers
