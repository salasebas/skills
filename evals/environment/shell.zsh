# By default zsh cancels the whole command when one glob matches nothing.
setopt NO_NOMATCH

# Workaround: the sandbox blocks SSH, so read GitHub over HTTPS there. Pushes stay on SSH, so
# they still get reviewed. Remove when a sandboxed `git ls-remote origin | cat` works over SSH.
if [[ ${SANDBOX_RUNTIME:-} == 1 && -z ${GIT_OVER_HTTPS:-} ]]; then
  export GIT_OVER_HTTPS=1
  git_config() {
    local n=${GIT_CONFIG_COUNT:-0}
    export GIT_CONFIG_KEY_$n=$1 GIT_CONFIG_VALUE_$n=$2 GIT_CONFIG_COUNT=$((n + 1))
  }
  git_config url.https://github.com/.insteadOf git@github.com:
  git_config url.git@github.com:.pushInsteadOf git@github.com:
  git_config credential.https://github.com.helper '!gh auth git-credential'
  unfunction git_config
fi
