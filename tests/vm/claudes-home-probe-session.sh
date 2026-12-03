#!/bin/bash
# Runs one short probe session in the VM, as the machine's user, on the smallest model, and prints
# with time stamps what the session's init event lists, its tool calls and reply, the result, and
# the marker files in /tmp/probe. Never run it in a checkout or on a workstation.
# Usage: claudes-home-probe-session.sh probe NAME PROMPT [claude arguments...]
#          claude from the probe's starting folder /opt/p3/start with the scratch checkout ~/egg
#          (after claudes-home-probe-setup.sh); the token comes from ~/.bashrc (devvm setup-dev)
#        claudes-home-probe-session.sh werkstatt NAME PROMPT [claude arguments...]
#          werkstatt-claude (after claudes-home-place.sh), with CLAUDE_CODE_OAUTH_TOKEN removed from
#          the shell and CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 exported
# The token is never printed. Records go to /tmp/probe/NAME.jsonl.
set -uo pipefail
mode=$1 name=$2 prompt=$3
shift 3
mkdir -p /tmp/probe
out=/tmp/probe/$name.jsonl
# shellcheck source=/dev/null
. ~/.bashrc
if [ "$mode" = probe ]; then
    cd /opt/p3/start || exit 1
    launch=(~/.local/bin/claude -p --model haiku --setting-sources user --add-dir "$HOME/egg")
else
    cd /tmp || exit 1
    launch=(env -u CLAUDE_CODE_OAUTH_TOKEN CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1
            PATH="$HOME/.local/bin:$PATH" werkstatt-claude -p --model haiku)
fi
"${launch[@]}" --output-format stream-json --verbose "$@" "$prompt" < /dev/null 2> "/tmp/probe/$name.err" |
    python3 -c 'import sys,time
for line in sys.stdin:
    sys.stdout.write("%.3f %s" % (time.time(), line))' > "$out"
echo "exit=$?"
python3 - "$out" <<'EOF'
import json, sys
for raw in open(sys.argv[1]):
    t, _, line = raw.partition(" ")
    try:
        ev = json.loads(line)
    except ValueError:
        print(t, "NOT JSON", line[:200]); continue
    if ev.get("type") == "system" and ev.get("subtype") == "init":
        for k in ("cwd", "model", "permissionMode", "slash_commands", "agents", "skills", "plugins", "mcp_servers", "memory_paths"):
            print(t, "init", k, "=", json.dumps(ev.get(k)))
        print(t, "init keys", sorted(ev))
    elif ev.get("type") == "assistant":
        for c in ev["message"]["content"]:
            if c.get("type") == "text":
                print(t, "assistant text:", c["text"][:1500])
            elif c.get("type") == "tool_use":
                print(t, "tool_use:", json.dumps(c.get("input"))[:300], c.get("name"))
    elif ev.get("type") == "user":
        for c in ev["message"]["content"]:
            if isinstance(c, dict) and c.get("type") == "tool_result":
                print(t, "tool_result:", str(c.get("content"))[:300])
    elif ev.get("type") == "result":
        print(t, "result:", ev.get("subtype"), "cost_usd=", ev.get("total_cost_usd"), "turns=", ev.get("num_turns"))
    elif ev.get("type") == "system":
        print(t, "system", ev.get("subtype"), json.dumps(ev)[:300])
EOF
echo "--- stderr"; head -c 2000 "/tmp/probe/$name.err"
echo "--- markers"; ls -la /tmp/probe
for f in /tmp/probe/*.log; do [ -e "$f" ] && { echo "== $f"; cut -c1-600 "$f"; }; done
[ "$mode" != probe ] || { echo "--- data.txt"; cat ~/egg/data.txt; }
[ "$mode" = probe ] || { echo "--- werkstatt-loaded"; werkstatt-loaded; echo "exit=$?"; }
