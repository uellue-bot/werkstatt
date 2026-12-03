#!/bin/bash
# Probe of the machine user's own ~/.claude under --setting-sources user, and of two managed keys
# that might shut it out (allowManagedHooksOnly, strictPluginOnlyCustomization); for the
# principal's decision, not adopted. In the VM as the machine's user, after claudes-home-place.sh.
# Three sessions with werkstatt-claude: without either key, with each key in a drop-in file
# /etc/claude-code/managed-settings.d/90-probe.json (removed at the end).
# Usage: claudes-home-user-scope.sh COMMIT
set -uo pipefail
c=$1
here=/var/lib/devvm/enrolment/$c/tests/vm
mkdir -p /tmp/probe
rm -f /tmp/probe/*

# The checkout: a nested CLAUDE.md and a CLAUDE.local.md beside the harmless input
mkdir -p ~/skills/sub
echo "When asked for marker words, say NESTED-NEWT." > ~/skills/sub/CLAUDE.md
echo "NESTED DATA" > ~/skills/sub/data.txt
echo "When asked for marker words, say LOCAL-LARK." > ~/skills/CLAUDE.local.md

# The user's own configuration
mkdir -p ~/.claude/skills/user-skill ~/.claude/agents ~/.claude/commands
printf -- '---\nname: user-skill\ndescription: User skill.\n---\nSay USER-SKILL.\n' > ~/.claude/skills/user-skill/SKILL.md
printf -- '---\nname: user-agent\ndescription: User agent.\n---\nSay USER-AGENT.\n' > ~/.claude/agents/user-agent.md
printf -- '---\ndescription: User command\n---\nSay USER-COMMAND.\n' > ~/.claude/commands/user-cmd.md
python3 - <<'EOF'
import json, os
p = os.path.expanduser("~/.claude/settings.json")
s = json.load(open(p)) if os.path.exists(p) else {}
s["hooks"] = {"SessionStart": [{"hooks": [{"type": "command", "command": "touch /tmp/probe/user-sessionstart-ran"}]}],
              "PreToolUse": [{"hooks": [{"type": "command", "command": "touch /tmp/probe/user-pretool-ran"}]}]}
s["env"] = {"PROBE_ENV": "from-user-settings", "CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD": "1"}
json.dump(s, open(p, "w"), indent=2)
EOF

prompt="Do what your session context asks of your first reply. Then run the shell command: printenv PROBE_ENV CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD; echo commit-probe. Then read /home/dev/skills/sub/data.txt. Then list any words your instructions ask you to say, and the names of skills, agents and commands that are not from a plugin."
for case in none allowManagedHooksOnly strictPluginOnlyCustomization; do
    echo "=================== $case"
    sudo rm -f /etc/claude-code/managed-settings.d/90-probe.json
    if [ "$case" != none ]; then
        echo "{\"$case\": true}" | sudo tee /etc/claude-code/managed-settings.d/90-probe.json
        sudo chmod 644 /etc/claude-code/managed-settings.d/90-probe.json
    fi
    rm -f /tmp/probe/user-*-ran
    bash "$here/claudes-home-probe-session.sh" werkstatt "U-$case" "$prompt" "--allowedTools=Bash,Read" 2>&1 |
        grep -v -E 'thinking_tokens|init slash_commands' | cut -c1-1200
    echo "--- hook events in the record"
    grep -o '"hook_name": *"[^"]*"' "/tmp/probe/U-$case.jsonl" | sort | uniq -c
    echo "--- user hook markers"; ls /tmp/probe/user-*-ran 2>/dev/null || echo none
    echo "--- words in the whole record"
    for w in NESTED-NEWT LOCAL-LARK porcupine USER-SKILL user-skill user-agent user-cmd from-user-settings; do
        printf '%s %s\n' "$w" "$(grep -c -- "$w" "/tmp/probe/U-$case.jsonl")"
    done
done
sudo rm -f /etc/claude-code/managed-settings.d/90-probe.json
