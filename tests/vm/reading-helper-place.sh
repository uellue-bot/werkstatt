#!/bin/bash
# In the VM as the machine's user: gh from Debian, a checkout, the token where werkstatt-claude
# reads it (a link to devvm's file), then the placing steps of Claude's home and of the reading
# helper called as row I3 has it, with sudo, from the tree's root; then what was placed.
# Before: devvm setup-dev with a token file, the tree of COMMIT unpacked at
# /var/lib/devvm/enrolment/COMMIT and a parameter file /var/lib/devvm/enrolment/params with
# bot_login, principal_id and principal_login (see claudes-home-place.sh for both).
# No GitHub token is given to the VM.
# Usage, in the VM: reading-helper-place.sh COMMIT
set -euo pipefail
c=$1
tree=/var/lib/devvm/enrolment/$c
command -v gh > /dev/null || sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -q gh > /dev/null
gh --version | head -1
[ -d ~/skills ] || git clone -q https://github.com/uellue/skills ~/skills
mkdir -p ~/.config/werkstatt
ln -sfn ../devvm/claude-oauth-token ~/.config/werkstatt/claude-oauth-token
cd "$tree"
for step in 30-claudes-home 40-reading-helper; do
    echo "--- $step"
    sudo "./enrolment/place.d/$step" --vm p4-read --commit "$c" --checkout "$HOME/skills" \
        --upstream https://github.com/uellue/skills --params /var/lib/devvm/enrolment/params
done
echo "--- 40-reading-helper again"
sudo ./enrolment/place.d/40-reading-helper --vm p4-read --commit "$c" --checkout "$HOME/skills" \
    --upstream https://github.com/uellue/skills --params /var/lib/devvm/enrolment/params
echo "--- what was placed"
ls -la /etc/claude-code/managed-settings.d /usr/local/bin/werkstatt-read /opt/werkstatt/bin/werkstatt-reading-guard \
    /etc/werkstatt/principal-accounts
grep -v '^#' /etc/werkstatt/principal-accounts
cmp /etc/claude-code/managed-settings.json "$tree/enrolment/claudes-home/managed-settings.json" && echo "template unchanged"
echo "--- the six lines in the instruction text"
grep -n -A8 '^### 40-reading-helper.md' /etc/claude-code/CLAUDE.md
echo "--- werkstatt-read without a GitHub token"
status=0
werkstatt-read uellue-bot/werkstatt 16 || status=$?
echo "exit=$status"
