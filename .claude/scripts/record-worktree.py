#!/usr/bin/env python3
"""PostToolUse: record which git worktree this Herdr pane last worked in.

Herdr only sees the folder Claude was started in, so its herdr-worktrees plugin
(herdr-config repo) reads this file to know what a pane is using.
"""
import json
import os
import re
import sys

pane = os.environ.get("HERDR_PANE_ID")
event = json.load(sys.stdin)
for path in ((event.get("tool_input") or {}).get("file_path"), event.get("cwd")):
    match = re.match(r"(.+?/\.worktrees/[^/]+)", path or "")
    if pane and match and os.path.isdir(match[1]):
        panes = os.path.expanduser("~/.local/state/herdr/plugins/herdr-worktrees/panes")
        os.makedirs(panes, exist_ok=True)
        with open(os.path.join(panes, pane), "w") as f:
            f.write(match[1])
        break
