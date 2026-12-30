# Spack software on Cascade

Settings and recipes for installing software with Spack for the team on Cascade. The shared copy of this repository is
`/reannz/project/reannz40001/spack`, and the team's software is installed there.

The steps are on Confluence:

- [Initial Spack Setup on Cascade](https://reannz.atlassian.net/wiki/spaces/RST/pages/5571280921): how this was made
- [Installing Packages on Cascade](https://reannz.atlassian.net/wiki/spaces/RST/pages/5567447058): add software
- [Uninstalling a Package using Spack](https://reannz.atlassian.net/wiki/spaces/RST/pages/5572526082): remove software

**This repository is public. Never add licensed files, or patches that contain licensed code.** They go in
`manual_sources` in the shared folder, which is not part of this repository.

| Folder | Contents |
|---|---|
| `environments` | What to install (`spack.yaml`) and the exact plan (`spack.lock`). Copy `template` to start |
| `spack_repo/packages` | Our own recipes, used before Spack's |
| `spack_config` | Spack's settings |
| `profile` | The file that loads Spack with these settings |
| `pbs_sdk` | Headers that Open MPI needs, from OpenPBS v23.06.06. They have their own licence, in `LICENSE` |
