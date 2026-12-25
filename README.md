# Spack software on Cascade

Settings and recipes for installing software with Spack for the team on Cascade. The shared copy of this repository is
`/reannz/project/reannz40001/spack_environments`, and the team's software is installed there.

**How to install something:**
[Installing a Package using Spack](https://reannz.atlassian.net/wiki/spaces/RST/pages/5567447097/Installing+a+Package+using+Spack)

**This repository is public. Never add licensed files, or patches that contain licensed code.** They go in
`modules/manual_sources` in the shared folder, which is not part of this repository.

| Folder | Contents |
|---|---|
| `modules/spack_repo/packages` | our own recipes, one folder for each package. Spack uses them before its own |
| `modules/spack_config` | Spack settings, such as the compiler and MPI. `spack install` puts software in your own folder |
| `modules/spack_config_everyone` | extra settings to install into the shared folder |
| `modules/pbs_sdk` | PBS headers that Open MPI needs |
| `users/USERNAME` | what each person installs for themselves (not in Git) |
