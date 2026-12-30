from spack.package import *

SOURCES = "/reannz/project/reannz40001/spack/manual_sources/orca"


class Orca(Package):
    """ORCA, a quantum chemistry program for DFT, coupled cluster and multireference
    calculations."""

    homepage = "https://www.faccts.de/orca"
    manual_download = True

    version(
        "7.0.0",
        sha256="e9b0d37b08662b37a185b6f3a3746783974eaebf480bdbfc9ea5c148c181eb94",
        url=f"file://{SOURCES}/orca_7_0_0_linux_x86-64_shared_openmpi418_avx2.tar.xz",
    )
    version(
        "6.1.1",
        sha256="5eaf676f9711a38835d609264321a30266b487b65477547802dedee982bc82d5",
        url=f"file://{SOURCES}/orca_6_1_1_linux_x86-64_shared_openmpi418_avx2.tar.xz",
    )

    depends_on("openmpi@4.1.8 ~cuda %gcc@12.3.0", type="run")
    depends_on("py-torch@2.12.1 maths=aocl", type="build", when="@7.0.0")

    def install(self, spec, prefix):
        install_tree(".", prefix.bin)
        if spec.satisfies("^py-torch"):
            torch = find_libraries("libtorch", spec["py-torch"].prefix, recursive=True)
            symlink(torch.directories[0], prefix.bin.lib.libtorch)

    def setup_run_environment(self, env):
        env.prepend_path("LD_LIBRARY_PATH", self.spec["openmpi"].prefix.lib)
        env.set("OMPI_MCA_hwloc_base_binding_policy", "none")
