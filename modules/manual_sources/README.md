# Sources that Spack cannot download

Put licensed files, and files that are no longer online, in a folder here named after the package. Git ignores
everything in this folder except this README. **Never add licensed files or patches that contain licensed code to Git.**

| File | Why it is here |
|---|---|
| `vasp/vasp.6.5.1.tgz` | licensed |
| `vasp/VASP_6.5.1_VTST_213.patch`, `vasp/vaspsol++-vtst-vasp_6.5.1.for_foss.patch` | contain VASP code |
| `vasp/vtstcode-213.tgz` | could not be downloaded from Cascade |
| `libbeef/BEEF-0.1.1-r16.tar` | no longer online |

The recipes in `modules/spack_repo` point here and check each file's checksum.
