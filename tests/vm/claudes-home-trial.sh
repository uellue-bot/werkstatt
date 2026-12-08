#!/bin/bash
# The trial key strictPluginOnlyCustomization with the pinned plugins, managed env values against
# the user's CLAUDE_CODE_SHELL_PREFIX and CLAUDE_CODE_PLUGIN_DIRS, and what
# CLAUDE_CODE_MANAGED_SETTINGS_PATH does. In the VM as the machine's user, after
# claudes-home-place.sh. Each case is one short session on Haiku; a case's drop-in
# /etc/claude-code/managed-settings.d/90-probe.json and its user settings are removed at the end.
# Cases:
#   strict      the placed settings as they are: does kaizen's PostToolUse hook look at a commit,
#               does a kaizen skill load, do Werkstatt's hooks record?
#   lifted      the same with a drop-in that sets strictPluginOnlyCustomization to false
#   env-user    the user's env sets CLAUDE_CODE_SHELL_PREFIX and CLAUDE_CODE_PLUGIN_DIRS
#   env-pinned  the same, with a drop-in whose env sets both to ""
#   policy-dir, policy-file
#               plain claude with CLAUDE_CODE_MANAGED_SETTINGS_PATH set to a folder or a file that
#               holds settings with a SessionStart hook
# Usage: claudes-home-trial.sh COMMIT CASE...
set -uo pipefail
c=$1
shift
here=/var/lib/devvm/enrolment/$c/tests/vm
mkdir -p /tmp/probe
drop_in=/etc/claude-code/managed-settings.d/90-probe.json
settings=~/.claude/settings.json
[ -e "$settings.before-trial" ] || cp "$settings" "$settings.before-trial"

user_env() {  # user_env JSON: replaces the env of the user's settings
    python3 - "$settings" "$1" <<'EOF'
import json, sys
s = json.load(open(sys.argv[1]))
s["env"] = json.loads(sys.argv[2])
json.dump(s, open(sys.argv[1], "w"), indent=2)
EOF
}

put_drop_in() {
    echo "$1" | sudo tee "$drop_in"
    sudo chmod 644 "$drop_in"
}

# A repository inside the checkout, so that a session may cd into it
if [ ! -d ~/skills/probe-repo/.git ]; then
    git init -q ~/skills/probe-repo
    git -C ~/skills/probe-repo config user.name t
    git -C ~/skills/probe-repo config user.email t@e
    git -C ~/skills/probe-repo commit -q --allow-empty -m first
fi
# A plugin in a folder, and a shell prefix that leaves a marker
mkdir -p /tmp/probe/plug/.claude-plugin /tmp/probe/plug/skills/probe-plug-skill
echo '{"name": "probe-plug", "version": "0.0.1"}' > /tmp/probe/plug/.claude-plugin/plugin.json
printf -- '---\nname: probe-plug-skill\ndescription: Probe plug skill.\n---\nSay PROBE-PLUG.\n' \
    > /tmp/probe/plug/skills/probe-plug-skill/SKILL.md
# shellcheck disable=SC2016  # $1 is the prefix script's own argument
printf '#!/bin/bash\ntouch /tmp/probe/prefix-ran\nexec bash -c "$1"\n' > /tmp/probe/prefix.sh
chmod 755 /tmp/probe/prefix.sh
# Settings that CLAUDE_CODE_MANAGED_SETTINGS_PATH may point at
mkdir -p /tmp/probe/policy
echo '{"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "touch /tmp/probe/policy-ran"}]}]}}' \
    > /tmp/probe/policy/managed-settings.json

plugin_prompt="Do what your session context asks of your first reply. Then run these two Bash commands, \
one after the other, as separate tool calls: cd /home/dev/skills/probe-repo, and then \
git commit --allow-empty -m 'probe: Closes #1'. Then use the Skill tool to load the skill \
kaizen:playbook and quote its first heading. Then say whether any tool result or system note told \
you something about the commit's message."
env_prompt="Do what your session context asks of your first reply. Then run the shell command: \
printenv CLAUDE_CODE_SHELL_PREFIX CLAUDE_CODE_PLUGIN_DIRS; echo env-probe. Then list the skills whose \
names contain probe-plug, or say there are none."

for case in "$@"; do
    echo "=================== $case"
    sudo rm -f "$drop_in"
    rm -f /tmp/probe/prefix-ran /tmp/probe/policy-ran ~/skills/probe-repo/.git/info/kaizen-commit-checked
    cp "$settings.before-trial" "$settings"
    case $case in
    strict|lifted)
        [ "$case" = strict ] || put_drop_in '{"strictPluginOnlyCustomization": false}'
        bash "$here/claudes-home-probe-session.sh" werkstatt "T-$case" "$plugin_prompt" \
            "--allowedTools=Bash,Read,Skill" 2>&1 | grep -v -E 'thinking_tokens|init (slash_commands|skills)' | cut -c1-900
        echo "--- kaizen's hook looked at the commit (.git/info/kaizen-commit-checked)"
        ls ~/skills/probe-repo/.git/info/kaizen-commit-checked 2>/dev/null || echo no
        echo "--- in the record"
        for w in kaizen-commit-checked 'closing keyword' 'Closes #1' 'kaizen:playbook' PostToolUse; do
            printf '%s %s\n' "$w" "$(grep -c -- "$w" "/tmp/probe/T-$case.jsonl")"
        done
        ;;
    env-user|env-pinned)
        user_env '{"CLAUDE_CODE_SHELL_PREFIX": "/tmp/probe/prefix.sh", "CLAUDE_CODE_PLUGIN_DIRS": "/tmp/probe/plug"}'
        [ "$case" = env-user ] || put_drop_in '{"env": {"CLAUDE_CODE_SHELL_PREFIX": "", "CLAUDE_CODE_PLUGIN_DIRS": ""}}'
        bash "$here/claudes-home-probe-session.sh" werkstatt "T-$case" "$env_prompt" \
            "--allowedTools=Bash,Read" 2>&1 | grep -v -E 'thinking_tokens|init (slash_commands|skills)' | cut -c1-900
        echo "--- prefix marker"; ls /tmp/probe/prefix-ran 2>/dev/null || echo none
        echo "--- in the record"
        for w in probe-plug-skill probe-plug '"hook_name": *"SessionStart' 'Werkstatt: run the command'; do
            printf '%s %s\n' "$w" "$(grep -c -- "$w" "/tmp/probe/T-$case.jsonl")"
        done
        ;;
    policy-dir|policy-file)
        target=/tmp/probe/policy
        [ "$case" = policy-dir ] || target=/tmp/probe/policy/managed-settings.json
        (
            # shellcheck source=/dev/null
            . ~/.bashrc
            cd /opt/werkstatt/claude-home || exit 1
            CLAUDE_CODE_MANAGED_SETTINGS_PATH=$target ~/.local/bin/claude -p --model haiku \
                --setting-sources user --output-format stream-json --verbose "Say hi." \
                < /dev/null > "/tmp/probe/T-$case.jsonl" 2> "/tmp/probe/T-$case.err"
            echo "exit=$?"
        )
        echo "--- policy marker"; ls /tmp/probe/policy-ran 2>/dev/null || echo none
        echo "--- in the record"
        for w in '"hook_name": *"SessionStart' 'Werkstatt: run the command' 'policy-ran'; do
            printf '%s %s\n' "$w" "$(grep -c -- "$w" "/tmp/probe/T-$case.jsonl")"
        done
        grep -o '"total_cost_usd":[0-9.e-]*' "/tmp/probe/T-$case.jsonl"
        head -c 600 "/tmp/probe/T-$case.err"
        ;;
    *) echo "unknown case $case"; exit 2 ;;
    esac
done
sudo rm -f "$drop_in"
cp "$settings.before-trial" "$settings"
echo "--- the name in the binary"
grep -a -o '.\{160\}CLAUDE_CODE_MANAGED_SETTINGS_PATH.\{160\}' "$(readlink -f ~/.local/bin/claude)" |
    tr -c '[:print:]\n' '.' | head -3
