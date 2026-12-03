#!/bin/bash
# In a VM as the machine's user, without devvm's enrolment hook: the machine half called as row
# I3 has it, from a tree unpacked at /var/lib/devvm/enrolment/COMMIT (owned by root), with a
# made-up Claude token on standard input, real sudo and the real installs; then werkstatt-done
# (no GitHub token: the two pushes fail), a second run (E56), and werkstatt-incoming on an
# unsigned commit. Upstream is the sandbox, https://github.com/werkstatt-sandbox/sandbox.
# Usage, in the VM: enrolment-machine-half.sh COMMIT
set -euo pipefail
c=$1
tree=/var/lib/devvm/enrolment/$c
upstream=https://github.com/werkstatt-sandbox/sandbox
[ -d ~/sandbox ] || git clone -q "$upstream" ~/sandbox
printf '%s\n' 'bot_name=Egg Bot' 'bot_email=egg@example.org' 'bot_login=uellue-bot' |
    sudo tee /var/lib/devvm/enrolment/params > /dev/null
call=(./enrolment/enrol --vm p6-trial --commit "$c" --checkout "$HOME/sandbox" --upstream "$upstream"
      --params /var/lib/devvm/enrolment/params --claude-token-stdin)
cd "$tree"
echo "--- first run"
status=0
echo sk-ant-oat01-made-up-for-a-trial | "${call[@]}" || status=$?
echo "exit=$status"
echo "--- what was placed"
cat /etc/werkstatt/enrolment /etc/werkstatt/own-key
stat -c '%a %U %n' ~/.config/werkstatt/claude-oauth-token /etc/werkstatt/enrolment /usr/local/bin/werkstatt-incoming
git config --global --get-regexp '^(user|gpg|commit|tag)\.'
git -C ~/sandbox remote -v
git -C ~/sandbox config remote.origin.gh-resolved
grep -c CLAUDE_CODE_OAUTH_TOKEN ~/.bashrc || true
~/.local/bin/claude --version
grep -A1 autoUpdatesChannel ~/.claude/settings.json
python3 -c 'import json, os; d = json.load(open(os.path.expanduser("~/.claude/plugins/installed_plugins.json"))); print({k: v[0]["gitCommitSha"] for k, v in d["plugins"].items()})'
PATH=$HOME/.local/bin:$PATH openspec --version
echo "--- werkstatt-done, no GitHub token"
status=0
PATH=$HOME/.local/bin:$PATH werkstatt-done || status=$?
echo "exit=$status"
echo "--- second run"
key=$(cat ~/.ssh/werkstatt-signing-key.pub)
status=0
echo sk-ant-oat01-second-made-up | "${call[@]}" > /dev/null || status=$?
echo "exit=$status"
[ "$key" = "$(cat ~/.ssh/werkstatt-signing-key.pub)" ] && echo "same signing key"
git config --global --get-all user.name
echo "--- werkstatt-incoming: an own commit, then an unsigned one"
cd ~/sandbox
git checkout -q -b p6-topic
git commit -q --allow-empty -m "own commit"
status=0; werkstatt-incoming p6-topic || status=$?; echo "exit=$status"
git -c commit.gpgSign=false commit -q --allow-empty -m "egg: foreign commit"
git checkout -q main
status=0; werkstatt-incoming p6-topic || status=$?; echo "exit=$status"
