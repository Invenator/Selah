#!/usr/bin/env bash
# PostToolUse hook: format the Rust file that was just edited.
file=$(python3 -I -c 'import json,sys; print(json.load(sys.stdin).get("tool_input",{}).get("file_path",""))')
case "$file" in
  *.rs) command -v rustfmt >/dev/null && rustfmt --edition 2024 "$file" ;;
esac
exit 0
