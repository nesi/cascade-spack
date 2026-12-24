#!/bin/bash
# Install software for everyone on Cascade, or try it in your own folder first.
#
#   ./install.sh --trial DIR NAME   build modules/environments/NAME in DIR and leave the shared folder alone
#   ./install.sh NAME               install it for everyone (from the shared folder)
#
# Run it on a login node. If it stops, fix the problem and run it again: finished packages are kept.
set -eo pipefail
SHARED=/reannz/project/reannz40001/spack_environments
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
stop() { echo "install.sh: $*" >&2; exit 1; }

TRIAL=
if [ "$1" = --trial ]; then
  [ $# = 3 ] || stop "usage: ./install.sh --trial DIR NAME"
  mkdir -p "$2"
  TRIAL=$(cd "$2" && pwd -P)
  shift 2
fi
NAME=${1%/}
E=$HERE/modules/environments/$NAME
[ $# = 1 ] && [ -f "$E/spack.yaml" ] ||
  stop "usage: ./install.sh [--trial DIR] NAME, where NAME is one of: $(ls "$HERE/modules/environments" | grep -v '^template$' | tr '\n' ' ')"
[ -x /usr/bin/gfortran ] || stop "run this on a login node, the compute nodes lack some build tools"

if [ -n "$TRIAL" ]; then
  # Same settings as the shared folder, but use the recipes in this copy and build everything in DIR
  OUT=$TRIAL
  C=$TRIAL/config
  mkdir -p "$C"
  cp -r "$HERE/modules/spack_config/." "$C"
  cat > "$C/config.yaml" <<EOC
config:
  install_tree:
    root: $TRIAL/install
  source_cache: $TRIAL/source_cache
  build_stage: [$TRIAL/stage]
EOC
  printf 'repos:\n- %s\n' "$HERE/modules/spack_repo" > "$C/repos.yaml"
  # The shared folder goes first, because Spack only finds its dependencies in the folders listed after it
  sed -i "s#^upstreams:#upstreams:\n  reannz40001:\n    install_tree: $SHARED/modules/install#" "$C/upstreams.yaml"
  sed -i "s#$SHARED/modules/modulefiles#$TRIAL/modulefiles#" "$C/modules.yaml"
  . "$HERE/profiles/spack_reannz40001.sh"
  export SPACK_USER_CONFIG_PATH=$C
  spack -e "$E" concretize -f   # plan again from spack.yaml, and write the exact plan to spack.lock
else
  OUT=$HERE
  [ "$HERE" = "$SHARED" ] || stop "to install for everyone, run $SHARED/install.sh"
  changes=$(git -c safe.directory="$HERE" -C "$HERE" status --porcelain)
  [ -z "$changes" ] || stop "the shared folder has changes that are not in Git:"$'\n'"$changes"
  [ -f "$E/spack.lock" ] || stop "$NAME has no spack.lock. Run a trial and commit the spack.lock it makes"
  umask 002   # so the whole team can look after it
  . "$HERE/profiles/spack_reannz40001.sh"
  # GCC 12.3.0 needs this for anything built with it to start on the compute nodes
  bash "$HERE/modules/build/1b_fix_libgcc_12.3.0.sh"
fi

# profile.sh can only use packages that are in the plan. Check that now, not after a long build
USED=$(grep -v '^ *#' "$E/profile.sh" | grep -oE '@[a-z0-9-]+@' | tr -d @ | sort -u || true)
for p in $USED; do
  grep -qE "\"name\": ?\"$p\"" "$E/spack.lock" ||
    stop "profile.sh uses @$p@, but $p is not part of this software. Take it out of $E/profile.sh, or add $p to spack.yaml"
done

# 8 jobs, because the login nodes limit each user to 8 CPUs
nice -n 10 spack -e "$E" install --no-cache --show-log-on-error -j 8
bash "$HERE/modules/build/check_compute_nodes.sh" $(spack -e "$E" find --format '{prefix}' | grep "^$OUT/")

# The profile users source: profile.sh with @package@ replaced by the folder of that package
text=$(cat "$E/profile.sh")
for p in $USED; do
  text=${text//@$p@/$(spack -e "$E" location -i "$p")}
done
mkdir -p "$OUT/profiles"
printf '%s\n' "$text" > "$OUT/profiles/$NAME.sh"
echo
echo "Finished. To use it:"
echo "  . $OUT/profiles/$NAME.sh"
