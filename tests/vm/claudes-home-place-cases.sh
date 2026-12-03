#!/bin/bash
# In the VM: the bot's fork as upstream, plugin_dir, and the rules behind upstream.
# No session is started: werkstatt-claude --version runs claude --version.
# Usage, in the VM after claudes-home-place.sh: claudes-home-place-cases.sh COMMIT
# The parameter file must name bot_login=uellue-bot for the first case.
set -uo pipefail
c=$1
tree=/var/lib/devvm/enrolment/$c
cd "$tree" || exit 1
step() { sudo ./enrolment/place.d/30-claudes-home --vm p3-home --commit "$c" --checkout "$HOME/skills" --upstream "$1" --params "$2"; echo "step exit=$?"; }
export PATH=$HOME/.local/bin:$PATH

echo "=== upstream is the bot's fork (bot_login=uellue-bot)"
step https://github.com/uellue-bot/skills /var/lib/devvm/enrolment/params
grep -n -A2 "^## The repository's rules" /etc/claude-code/CLAUDE.md
grep upstream_is_bot_fork /etc/werkstatt/claude-home

echo "=== plugin_dir"
printf 'bot_login=uellue-bot\nplugin_dir=plugins/kaizen\n' > /tmp/params-plugin
step https://github.com/uellue/skills /tmp/params-plugin
werkstatt-claude --version; echo "exit=$?"
printf 'plugin_dir=../etc\n' > /tmp/params-bad
step https://github.com/uellue/skills /tmp/params-bad

echo "=== the rules behind upstream: a local upstream that moves after the enrolment"
rm -rf /tmp/up && git init -q -b main /tmp/up && cd /tmp/up && echo "RULES ONE" > CLAUDE.md && git add . && git -c user.name=t -c user.email=t@e commit -qm one && git config uploadpack.allowFilter true
cd "$tree" || exit 1
step file:///tmp/up /var/lib/devvm/enrolment/params
werkstatt-claude --version; echo "exit=$? (no line expected above the version)"
cd /tmp/up && echo "RULES TWO" > CLAUDE.md && git -c user.name=t -c user.email=t@e commit -qam two && git rev-parse HEAD
werkstatt-claude --version; echo "exit=$?"
mv /tmp/up /tmp/up-gone
werkstatt-claude --version; echo "exit=$?"
mv /tmp/up-gone /tmp/up

echo "=== back to the main placing"
cd "$tree" && step https://github.com/uellue/skills /var/lib/devvm/enrolment/params
