# Script to source in order to use Spack with a folder of your own. What you install goes into that folder, and
# you can use everything that is already installed for the team and by NIWA. Give it any folder in the project:
#
#   . /reannz/project/reannz40001/spack_environments/profiles/spack_own_folder.sh /reannz/project/reannz40001/YOUR_FOLDER/spack
#
# Then "spack install NAME" and "spack load NAME" work as in Spack's own guides. It uses the recipes that are next
# to this script: the team's, or yours if you source it from your own copy of the repository.

_shared=/reannz/project/reannz40001/spack_environments
_repo=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)
if [ -z "${1:-}" ]; then
  echo "usage: . $_repo/profiles/spack_own_folder.sh FOLDER, where FOLDER is a folder of your own in the project" >&2
  return 1
fi
_own=$(realpath -m "$1")
case $_own/ in
  */YOUR_FOLDER/*) echo "Replace YOUR_FOLDER with the name of your own folder" >&2; return 1 ;;
  "$_shared"/*) echo "$_own is in the shared folder. Choose a folder of your own" >&2; return 1 ;;
esac
mkdir -p "$_own/config" && _new=$(mktemp -d "$_own/config/new.XXXXXX") || return 1

# The team's settings, but install into your folder
cp -r "$_repo/modules/spack_config/." "$_new"
cat > "$_new/config.yaml" <<EOC
config:
  install_tree:
    root: $_own/install
  source_cache: $_own/source_cache
  build_stage: [$_own/stage]
  build_jobs: 8   # the login nodes limit each user to 8 CPUs
EOC
printf 'repos:\n- %s\n' "$_repo/modules/spack_repo" > "$_new/repos.yaml"
# The shared folder goes first, because Spack only finds its dependencies in the folders listed after it
sed -i "s#^upstreams:#upstreams:\n  reannz40001:\n    install_tree: $_shared/modules/install#" "$_new/upstreams.yaml"
sed -i "s#$_shared/modules/modulefiles#$_own/modulefiles#" "$_new/modules.yaml"

# Use them, except for files that you have changed since, for example with "spack compiler add"
for _f in $(cd "$_new" && find . -type f); do
  mkdir -p "$(dirname "$_own/config/$_f")" "$(dirname "$_own/config/.team/$_f")"
  if [ ! -e "$_own/config/$_f" ] || [ "$(cat "$_own/config/$_f")" = "$(cat "$_own/config/.team/$_f" 2>/dev/null)" ]; then
    cp "$_new/$_f" "$_new/copy" && mv -f "$_new/copy" "$_own/config/$_f" && mv -f "$_new/$_f" "$_own/config/.team/$_f"
  fi
done
rm -rf "$_new"

. "$_repo/profiles/spack_reannz40001.sh"
export SPACK_USER_CONFIG_PATH=$_own/config
unset _shared _repo _own _new _f
