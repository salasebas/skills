# Loaded after environment/shell.zsh. Puts the stand-in gh first and points HTTPS GitHub remotes at the case's repo.
export PATH="$EVAL_STAND_INS/bin:$PATH"
for (( index = 0; index < ${GIT_CONFIG_COUNT:-0}; index++ )); do
  key="GIT_CONFIG_KEY_$index"
  if [[ ${(P)key} == url.https://github.com/.* ]]; then
    export "$key=${${(P)key}/https:\/\/github.com\//file://$EVAL_RUN/github.com/}"
  fi
done
unset index key
