# Spack software on Cascade

Settings and recipes for installing software with Spack for the team on Cascade. The shared copy of this repository is
`/reannz/project/reannz40001/spack_environments`, and the team's software is installed there.

The steps are on Confluence:

- [Installing a Package using Spack](https://reannz.atlassian.net/wiki/spaces/RST/pages/5567447097/Installing+a+Package+using+Spack):
  start here, to use software or install it for yourself
- [Installing Packages on Cascade](https://reannz.atlassian.net/wiki/spaces/RST/pages/5567447058/Installing+Packages+on+Cascade):
  install it for everyone, or uninstall it

**This repository is public. Never add licensed files, or patches that contain licensed code.** They go in
`modules/manual_sources` in the shared folder, which is not part of this repository.

Only the files for installing and uninstalling packages belong here. Builds, installed software, downloads and logs stay on
Cascade, and `.gitignore` keeps them out.

| Folder | Contents |
|---|---|
| `modules/environments` | what to build for each piece of software (`spack.yaml`) and the exact plan (`spack.lock`). Copy `template` to start |
| `modules/spack_repo/packages` | our own recipes, used before Spack's |
| `modules/spack_config` | Spack settings, for everyone. What you install goes in your home directory, in `~/spack` |
| `modules/pbs_sdk` | PBS headers that Open MPI needs |
