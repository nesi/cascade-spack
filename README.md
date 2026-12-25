# Spack software on Cascade

Settings and recipes for installing software with Spack for the team on Cascade. The shared copy of this repository is
`/reannz/project/reannz40001/spack_environments`, and the team's software is installed there.

The steps are on Confluence:

- [Installing a Package using Spack](https://reannz.atlassian.net/wiki/spaces/RST/pages/5567447097/Installing+a+Package+using+Spack):
  start here, to use software or install it for yourself
- [Installing Packages on Cascade](https://reannz.atlassian.net/wiki/spaces/RST/pages/5567447058/Installing+Packages+on+Cascade):
  install it for everyone

**This repository is public. Never add licensed files, or patches that contain licensed code.** They go in
`modules/manual_sources` in the shared folder, which is not part of this repository.

| Folder | Contents |
|---|---|
| `users/USERNAME` | what each person installs for themselves, and their copy of this repository (not in Git) |
| `modules/environments` | what to build for each piece of software (`spack.yaml`) and the exact plan (`spack.lock`). Copy `template` to start |
| `modules/spack_repo/packages` | our own recipes, used before Spack's |
| `modules/spack_config` | Spack settings. What you install goes in your own folder |
| `modules/spack_config_everyone` | extra settings to install into the shared folder |
| `modules/pbs_sdk` | PBS headers that Open MPI needs |
