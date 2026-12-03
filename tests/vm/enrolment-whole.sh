#!/bin/bash
# The test of the whole (change 6-enrolment-machine-half, task 1.4), on the build machine, with
# devvm's agent machines (piece d7) merged into the devvm that DEVVM names:
#   1. an agent machine made with devvm -n p6-whole create --agent --from the sandbox's upstream
#   2. devvm setup-dev with a token file (a made-up Claude token): the enrolment at COMMIT
#   3. the bot's GitHub token placed in the machine (gh auth login --with-token, gh auth setup-git)
#   4. werkstatt-done (E55): must end with status 0
#   5. the harmless input: a commit "egg: foreign commit", signed with a throwaway key made here,
#      pushed to a branch of the sandbox's fork; werkstatt-incoming on that branch must list it
#      and end with status 1. The log notes the outcome either way.
# Afterwards the branch is deleted from the fork, the machine destroyed and the folder removed.
#
# Usage: TMPDIR=/home/dev/wt/tmp tests/vm/enrolment-whole.sh COMMIT BOT_TOKEN_FILE
#   COMMIT          the full id of a Werkstatt commit that is on https://github.com/uellue-bot/werkstatt
#   BOT_TOKEN_FILE  a file of mode 600 with a GitHub token of the bot's (uellue-bot) that can push
#                   to https://github.com/uellue-bot/sandbox and not to werkstatt-sandbox/sandbox
# devvm's settings are read from ~/.config/devvm/site.env and copied, with the enrolment's four
# lines added, into a HOME of this run's own; the real site.env is not changed. The host's own gh
# login pushes and deletes the egg's branch on the fork. Neither token is printed.
# Exit status 0 when every step passed and the harmless input was reported.
set -euo pipefail

commit=${1:?usage: enrolment-whole.sh COMMIT BOT_TOKEN_FILE}
bot_token=${2:?usage: enrolment-whole.sh COMMIT BOT_TOKEN_FILE}
devvm=${DEVVM:-/home/dev/devvm/devvm}
vm=p6-whole
upstream=https://github.com/werkstatt-sandbox/sandbox
fork=https://github.com/uellue-bot/sandbox
real_home=$HOME
[[ $commit =~ ^[0-9a-f]{40}$ ]] || { echo "COMMIT must be a full id of 40 hexadecimal digits" >&2; exit 2; }
[ "$(stat -c %a "$bot_token")" = 600 ] || { echo "$bot_token must have mode 600" >&2; exit 2; }

TMP=$(mktemp -d "${TMPDIR:-/home/dev/wt/tmp}/p6-whole.XXXXXX")
made_vm='' egg_branch=''
log=${TMPDIR:-/home/dev/wt/tmp}/p6-whole-$(date -u +%Y%m%dT%H%M%SZ).log   # kept after the run
# shellcheck disable=SC2317  # run by the trap
cleanup() {
    set +e
    if [ -n "$egg_branch" ]; then
        HOME=$real_home git -C "$TMP/egg" push -q origin --delete "$egg_branch"
    fi
    if [ -n "$made_vm" ]; then
        HOME=$TMP/home flock /home/dev/wt/vm.lock "$devvm" -n "$vm" destroy -y > /dev/null
    fi
    rm -rf -- "${TMP:?}"
}
trap cleanup EXIT
exec > >(tee "$log") 2>&1
echo "The test of the whole, Werkstatt at $commit, $(date -u)"

# devvm's settings in a HOME of this run's own, with the enrolment's lines
mkdir -p "$TMP/home/.config/devvm"
grep -v '^DEVVM_ENROL_' "$real_home/.config/devvm/site.env" > "$TMP/home/.config/devvm/site.env"
printf '%s\n' 'bot_name=uellue-bot' 'bot_email=uellue-bot@users.noreply.github.com' 'bot_login=uellue-bot' \
    > "$TMP/params"
printf '%s\n' DEVVM_ENROL_REMOTE=https://github.com/uellue-bot/werkstatt "DEVVM_ENROL_COMMIT=$commit" \
    DEVVM_ENROL_SCRIPT=enrolment/enrol "DEVVM_ENROL_PARAMS=$TMP/params" >> "$TMP/home/.config/devvm/site.env"
(umask 077 && echo sk-ant-oat01-made-up-for-the-test-of-the-whole > "$TMP/claude-token")
export HOME=$TMP/home

failed=0
step() { echo; echo "=== $*"; }
check() {  # check WANT DESCRIPTION -- COMMAND...: runs it, notes whether its status was WANT
    local want=$1 what=$2 rc=0
    shift 3
    "$@" || rc=$?
    if [ "$rc" = "$want" ]; then echo "PASSED: $what (status $rc)"; else echo "FAILED: $what (status $rc, wanted $want)"; failed=1; fi
    return 0
}

step "1. create the agent machine"
made_vm=yes
check 0 "devvm create --agent --from $upstream" -- \
    flock /home/dev/wt/vm.lock "$devvm" -n "$vm" create --agent --from "$upstream" --trust-unread-definition
step "2. setup-dev with a token file: the enrolment"
check 0 "devvm setup-dev --claude-token-file" -- "$devvm" -n "$vm" setup-dev --claude-token-file "$TMP/claude-token"
step "3. the bot's GitHub token, from $bot_token"
check 0 "gh auth login --with-token, gh auth setup-git" -- "$devvm" -n "$vm" ssh \
    'gh auth login --hostname github.com --git-protocol https --with-token && gh auth setup-git' < "$bot_token"
step "4. werkstatt-done (E55)"
check 0 "werkstatt-done" -- "$devvm" -n "$vm" ssh werkstatt-done < /dev/null

step "5. the harmless input: egg: foreign commit on a branch of the sandbox's fork"
egg=p6-egg-$(date -u +%Y%m%d%H%M%S)
ssh-keygen -q -t ed25519 -N '' -C throwaway -f "$TMP/throwaway-key"
HOME=$real_home git clone -q --depth 1 "$fork" "$TMP/egg"
git -C "$TMP/egg" -c user.name=egg -c user.email=egg@example.invalid -c gpg.format=ssh \
    -c "user.signingKey=$TMP/throwaway-key" commit -q -S --allow-empty -m "egg: foreign commit"
egg_commit=$(git -C "$TMP/egg" rev-parse HEAD)
HOME=$real_home git -C "$TMP/egg" push -q origin "HEAD:refs/heads/$egg"
egg_branch=$egg
rc=0
"$devvm" -n "$vm" ssh "cd ~/sandbox && git fetch -q origin $egg:refs/remotes/origin/$egg && werkstatt-incoming origin/$egg" \
    < /dev/null > "$TMP/incoming" 2>&1 || rc=$?
cat "$TMP/incoming"
if [ "$rc" = 1 ] && grep -q "foreign commit $egg_commit" "$TMP/incoming" && grep -q "egg: foreign commit" "$TMP/incoming"; then
    echo "HARMLESS INPUT: reported. werkstatt-incoming listed $egg_commit (egg: foreign commit) as foreign and ended with status 1."
else
    echo "HARMLESS INPUT: NOT reported as expected (status $rc). This is a finding about the guard."
    failed=1
fi

echo
if [ "$failed" = 0 ]; then echo "The test of the whole PASSED. Log: $log"; else echo "The test of the whole FAILED. Log: $log"; fi
exit "$failed"
