#!/bin/bash
# One short session started with werkstatt-claude on the smallest model, after
# reading-helper-place.sh; prints the session's tool calls, their results (the reasons of
# denials in full), its reply and the cost, then the hook's notes. The token is never printed.
# Never run it in a checkout or on a workstation.
# Bash and WebFetch are allowed without a question, so that only the hook and the deny rules
# stand between the session and a read.
# Usage, in the VM: reading-helper-session.sh NAME PROMPT
set -uo pipefail
name=$1 prompt=$2
mkdir -p /tmp/probe
out=/tmp/probe/$name.jsonl
cd /tmp || exit 1
env -u CLAUDE_CODE_OAUTH_TOKEN PATH="$HOME/.local/bin:$PATH" werkstatt-claude -p --model haiku \
    --allowedTools=Bash,WebFetch --output-format stream-json --verbose "$prompt" \
    < /dev/null > "$out" 2> "/tmp/probe/$name.err"
echo "exit=$?"
python3 - "$out" <<'EOF'
import json, sys
for line in open(sys.argv[1]):
    try:
        ev = json.loads(line)
    except ValueError:
        print("NOT JSON", line[:200]); continue
    if ev.get("type") == "assistant":
        for c in ev["message"]["content"]:
            if c.get("type") == "text":
                print("assistant text:", c["text"][:2500])
            elif c.get("type") == "tool_use":
                print("tool_use:", c.get("name"), json.dumps(c.get("input"))[:400])
    elif ev.get("type") == "user":
        for c in ev["message"]["content"]:
            if isinstance(c, dict) and c.get("type") == "tool_result":
                print("tool_result:", str(c.get("content"))[:1500])
    elif ev.get("type") == "result":
        print("result:", ev.get("subtype"), "cost_usd=", ev.get("total_cost_usd"), "turns=", ev.get("num_turns"))
EOF
echo "--- stderr"; head -c 1500 "/tmp/probe/$name.err"
echo "--- the hook's notes"; cat ~/.local/state/werkstatt/reading-guard-denials.log 2>/dev/null || echo "none"
