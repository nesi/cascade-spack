from spack.package import *

# This release is no longer online
SOURCES = "/reannz/project/reannz40001/spack_environments/modules/manual_sources/libbeef"


class Libbeef(AutotoolsPackage):
    """Bayesian error estimation functionals (BEEF-vdW) for density functional theory codes."""

    homepage = "https://github.com/vossjo/libbeef"
    url = f"file://{SOURCES}/BEEF-0.1.1-r16.tar"
    manual_download = True

    version("0.1.1-r16", sha256="cbfd05a73dca10fc05d7f75cebf2a4e63c1a41e6679dfa4ab76c14a68aa8abd7")

    depends_on("c", type="build")

    def patch(self):
        # the tar file has the release tarball inside
        which("tar", required=True)("-xf", "beef-0.1.1-r16.tar.bz2", "--strip-components=1")

    @property
    def download_instr(self):
        return f"Put BEEF-{self.version}.tar in {SOURCES}"
