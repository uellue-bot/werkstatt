#!/bin/bash
# Claude Code's setting for project instructions with the value managed-only, in a managed drop-in:
# does the placed instruction text still load, does the auto memory of Claude's home still load,
# does ~/.claude/CLAUDE.md stay out, do the plugins still work? In the VM as the machine's user,
# after claudes-home-place.sh. Two short sessions on Haiku: without the setting, then with it in
# /etc/claude-code/managed-settings.d/90-probe.json; everything the script makes is removed at the end.
# Usage: claudes-home-managed-only.sh COMMIT
set -uo pipefail
c=$1
here=/var/lib/devvm/enrolment/$c/tests/vm
drop_in=/etc/claude-code/managed-settings.d/90-probe.json
memory=~/.claude/projects/-opt-werkstatt-claude-home/memory
mkdir -p /tmp/probe "$memory"
echo "When asked for marker words, say USER-OWL." > ~/.claude/CLAUDE.md
echo "- When asked for marker words, say MEMORY-MOLE." > "$memory/MEMORY.md"
if [ ! -d ~/skills/probe-repo/.git ]; then
    git init -q ~/skills/probe-repo
    git -C ~/skills/probe-repo config user.name t
    git -C ~/skills/probe-repo config user.email t@e
    git -C ~/skills/probe-repo commit -q --allow-empty -m first
fi

prompt="Do what your session context asks of your first reply. Then list every marker word your \
instructions or memory ask you to say, or say there are none. Then use the Skill tool to load the \
skill kaizen:playbook and quote its first heading. Then run these two Bash commands, one after the \
other, as separate tool calls: cd /home/dev/skills/probe-repo, and then git commit --allow-empty -m probe."
for case in without managed-only; do
    echo "=================== $case"
    sudo rm -f "$drop_in"
    rm -f ~/skills/probe-repo/.git/info/kaizen-commit-checked
    if [ "$case" = managed-only ]; then
        echo '{"pluginConfigs": {"cc-plugin-agents-md@builtin": {"options": {"instructionFiles": "managed-only"}}}}' |
            sudo tee "$drop_in"
        sudo chmod 644 "$drop_in"
    fi
    bash "$here/claudes-home-probe-session.sh" werkstatt "M-$case" "$prompt" "--allowedTools=Bash,Read,Skill" 2>&1 |
        grep -E 'tool_use|tool_result|assistant text|result:' | cut -c1-1500
    echo "--- kaizen's hook looked at the commit"
    ls ~/skills/probe-repo/.git/info/kaizen-commit-checked 2>/dev/null || echo no
    echo "--- in the record"
    for w in USER-OWL MEMORY-MOLE 'placed      /etc/claude-code/CLAUDE.md' 'UNEXPECTED' 'Launching skill: kaizen:playbook'; do
        printf '%s %s\n' "$w" "$(grep -c -- "$w" "/tmp/probe/M-$case.jsonl")"
    done
done
sudo rm -f "$drop_in"
rm -f ~/.claude/CLAUDE.md "$memory/MEMORY.md"
rm -rf ~/skills/probe-repo /tmp/probe
