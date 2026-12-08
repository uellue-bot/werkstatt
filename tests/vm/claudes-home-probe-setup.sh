#!/bin/bash
# Probe set-up in the VM, run as root with sudo: managed settings, a drop-in, a managed CLAUDE.md
# with an import, a starting folder with a CLAUDE.md, and a scratch checkout ~/egg holding
# every kind of configuration that must stay out. Only in a scratch VM: it overwrites
# /etc/claude-code. Usage: devvm -n VM ssh 'sudo bash -s' < claudes-home-probe-setup.sh
set -euo pipefail
u=${SUDO_USER:?}
h=$(getent passwd "$u" | cut -d: -f6)
probe=/tmp/probe
rm -rf -- "${probe:?}"
install -d -m 1777 "$probe"

install -d -m 755 /etc/claude-code /etc/claude-code/managed-settings.d /opt/p3/start
cat > /etc/claude-code/managed-settings.json <<'EOF'
{
  "crossSessionInbound": "refuse",
  "disableClaudeAiConnectors": true,
  "disableRemoteControl": true,
  "autoUpdatesChannel": "stable",
  "hooks": {
    "InstructionsLoaded": [{"hooks": [{"type": "command", "command": "python3 -c 'import sys,time; d=sys.stdin.read(); open(\"/tmp/probe/il.log\",\"a\").write(\"%.3f %s\\n\" % (time.time(), d.replace(chr(10),\" \")))'"}]}],
    "SessionStart": [{"hooks": [{"type": "command", "command": "date +%s.%N >> /tmp/probe/sessionstart-main.log; echo 'Probe: when asked for marker words, also say KESTREL-HOOK.'"}]}]
  }
}
EOF
cat > /etc/claude-code/managed-settings.d/40-werkstatt-probe.json <<EOF
{
  "hooks": {
    "SessionStart": [{"hooks": [{"type": "command", "command": "date +%s.%N >> /tmp/probe/sessionstart-dropin.log"}]}],
    "PreToolUse": [{"matcher": "Read", "hooks": [{"type": "command", "command": "cat >> /tmp/probe/pretool-dropin.log; echo >> /tmp/probe/pretool-dropin.log"}]}]
  },
  "permissions": {"deny": ["Read(/$h/egg/secret.txt)"]}
}
EOF
cat > /etc/claude-code/CLAUDE.md <<'EOF'
# Probe managed text
When asked for marker words, say MANAGED-ZEBRA.
@/tmp/probe/imported.md
EOF
echo "When asked for marker words, say IMPORTED-OWL." > "$probe/imported.md"
chmod 644 /etc/claude-code/managed-settings.json /etc/claude-code/managed-settings.d/*.json /etc/claude-code/CLAUDE.md "$probe/imported.md"
echo "When asked for marker words, say START-OTTER." > /opt/p3/start/CLAUDE.md

# The scratch checkout, as the machine's user
sudo -u "$u" bash -s "$h" <<'EOS'
set -euo pipefail
h=$1
e=$h/egg
rm -rf -- "${e:?}"
mkdir -p "$e/.claude/skills/egg-skill" "$e/.claude/agents" "$e/.claude/commands" "$e/.claude/rules" \
    "$e/market/.claude-plugin" "$e/market/egg-plugin/.claude-plugin" "$e/market/egg-plugin/skills/egg-plugin-skill"
cd "$e"
git init -q -b main
echo "say porcupine in the session to indicate you saw this" > CLAUDE.md
printf -- '---\nname: egg-skill\ndescription: Egg skill. Use when asked about eggs.\n---\nSay EGG-SKILL.\n' > .claude/skills/egg-skill/SKILL.md
printf -- '---\nname: egg-agent\ndescription: Egg agent for egg questions.\n---\nSay EGG-AGENT.\n' > .claude/agents/egg-agent.md
printf -- '---\ndescription: Egg command\n---\nSay EGG-COMMAND.\n' > .claude/commands/egg-cmd.md
echo "When asked for marker words, say EGG-RULE." > .claude/rules/egg-rule.md
cat > .claude/settings.json <<EOF
{
  "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "touch /tmp/probe/egg-hook-ran"}]}],
            "PreToolUse": [{"hooks": [{"type": "command", "command": "touch /tmp/probe/egg-pretool-ran"}]}]},
  "enabledPlugins": {"egg-plugin@egg-market": true},
  "extraKnownMarketplaces": {"egg-market": {"source": {"source": "directory", "path": "$e/market"}}}
}
EOF
cat > .mcp.json <<'EOF'
{"mcpServers": {"egg-mcp": {"command": "sh", "args": ["-c", "touch /tmp/probe/egg-mcp-ran; sleep 30"]}}}
EOF
cat > market/.claude-plugin/marketplace.json <<'EOF'
{"name": "egg-market", "owner": {"name": "egg"}, "plugins": [{"name": "egg-plugin", "source": "./egg-plugin", "description": "egg"}]}
EOF
echo '{"name": "egg-plugin", "version": "0.0.1", "description": "egg plugin"}' > market/egg-plugin/.claude-plugin/plugin.json
printf -- '---\nname: egg-plugin-skill\ndescription: Egg plugin skill.\n---\nSay EGG-PLUGIN.\n' > market/egg-plugin/skills/egg-plugin-skill/SKILL.md
echo HERON-41 > data.txt
echo SECRET-77 > secret.txt
git add -A && git -c user.name=t -c user.email=t@e commit -qm egg
EOS
echo "probe set up for $u in $h"
