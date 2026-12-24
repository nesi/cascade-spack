# Script to source in order to setup the shared NIWA Spack with the reannz40001
# project configuration (installs go to /reannz/project/reannz40001/spack_environments/modules/install)

# Bash function tracing (set -T) lets a DEBUG trap print into command substitutions,
# which breaks Spack's setup script and the spack command. Turn it off if it is on.
if [ -n "${BASH_VERSION:-}" ]; then
  case $- in
    *T*) set +T; echo "note: turned off bash function tracing (set -T), it breaks Spack" >&2 ;;
  esac
fi
# Left behind by a failed load, and makes Spack silently skip the next one
unset _sp_initializing

export SPACK_USER_CONFIG_PATH=/reannz/project/reannz40001/spack_environments/modules/spack_config
. /opt/niwa/profile/spack_v0.23_2025.05.1.sh
