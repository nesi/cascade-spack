# Spack software on Cascade

Everything needed to install software with Spack for the team on Cascade. The shared copy of this repository is
`/reannz/project/reannz40001/spack_environments`, and the software is installed there.

**How to install something:**
[Installing Packages on Cascade](https://reannz.atlassian.net/wiki/spaces/RST/pages/5567447058/Installing+Packages+on+Cascade)

In short, from your own clone on a login node, and then from the shared folder once your pull request is merged:

```bash
./install.sh --trial ../spack-trial NAME_VERSION   # try it in your own folder
./sync.sh && ./install.sh NAME_VERSION             # install it for everyone
```

**This repository is public. Never add licensed files, or patches that contain licensed code.** They go in
[`modules/manual_sources`](modules/manual_sources/README.md), which Git ignores.

## What is where

| Path | Contents |
|---|---|
| `install.sh`, `sync.sh` | install software, update the shared folder from GitHub |
| `modules/environments/NAME_VERSION` | what to build (`spack.yaml`), the exact plan (`spack.lock`) and what users source (`profile.sh`) |
| `modules/environments/template` | copy this to start |
| `modules/spack_repo/packages` | our own recipes, used before Spack's |
| `modules/spack_config` | Spack settings, compilers, and the NIWA Spack whose packages we reuse |
| `modules/build` | how GCC 12.3.0 and Open MPI 4.1.5 were built, and the compute node check |
| `modules/pbs_sdk` | PBS headers that Open MPI needs |
| `modules/manual_sources` | files Spack cannot download (not in Git) |
| `profiles` | what users source (made by `install.sh`, not in Git) |
| `modules/install`, `source_cache`, `modulefiles` | made by Spack (not in Git) |
