#!/usr/bin/env bash
# Read-only repo checks for /repo-verify-change. Prints one line per check:
#   PASS|FAIL|WARN|SKIP  <name> - <detail>
# Never edits files, commits or pushes. Exit code 1 if any check failed.
# Run from anywhere inside the repo.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2

fails=0
report() { # status name detail
  printf '%-5s %s - %s\n' "$1" "$2" "$3"
  [ "$1" = FAIL ] && fails=$((fails + 1))
}

branch=$(git branch --show-current)
base_ref=origin/main
git rev-parse --verify -q "$base_ref" >/dev/null || base_ref=main
base=$(git merge-base "$base_ref" HEAD 2>/dev/null || true)
if [ -z "$base" ]; then
  report FAIL base "cannot find where this branch left $base_ref; run: git fetch origin"
  exit 1
fi
self=".claude/skills/repo-verify-change/check-repo.sh"

# 1. Forbidden files tracked by Git
bad=$(git ls-files | grep -E '(^|/)\.env|(^|/)CLAUDE\.local\.md$|\.jks$|\.keystore$' || true)
if [ -n "$bad" ]; then
  report FAIL tracked-files "tracked but must not be: $(echo "$bad" | tr '\n' ' ')"
else
  report PASS tracked-files "no .env*, CLAUDE.local.md or signing keys tracked"
fi

# 2. Secrets in lines added on this branch (names file:line, never prints the value)
patterns='-----BEGIN [A-Z ]*PRIVATE KEY-----|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|npg_[A-Za-z0-9]{10,}|postgres(ql)?://[^:/@[:space:]$]+:[^@[:space:]$]+@|Bearer [A-Za-z0-9._-]{30,}'
hits=$(
  git diff --no-color -U0 "$base" -- . ":(exclude)$self" |
    awk -v pat="$patterns" '
      /^\+\+\+ b\// { file = substr($0, 7); next }
      /^@@/ { match($0, /\+[0-9]+/); line = substr($0, RSTART + 1, RLENGTH - 1) - 1; next }
      /^\+/ { line++; if ($0 ~ pat) print file ":" line }
    ' | sort -u
)
if [ -n "$hits" ]; then
  report FAIL secrets "possible secret at: $(echo "$hits" | tr '\n' ' ')"
else
  report PASS secrets "no secret-like text in lines added on this branch"
fi

# 3. Branch name
case "$branch" in
  main) report SKIP branch-name "on main (work on a branch and open a pull request)" ;;
  "") report WARN branch-name "detached HEAD" ;;
  *)
    if echo "$branch" | grep -Eq '^(greatness|david)/(feat|fix|docs|refactor|test|chore|ci|build)/[a-z0-9][a-z0-9-]*$'; then
      report PASS branch-name "$branch"
    elif echo "$branch" | grep -Eq '^(feat|fix|docs|refactor|test|chore|ci|build)/'; then
      report SKIP branch-name "$branch is an older name; the rule applies to new branches"
    else
      report FAIL branch-name "$branch should be <greatness|david>/<type>/<short-topic>"
    fi
    ;;
esac

# 4. Commit subjects and attribution lines (commits on this branch only, merges skipped)
subject_re='^(feat|fix|docs|refactor|test|chore|ci|build)\((core|domain|api|import|ios|android|ci|docs|claude)\)!?: .+'
bad_subjects=""
bad_attr=""
count=0
for c in $(git rev-list --no-merges "$base"..HEAD); do
  count=$((count + 1))
  subj=$(git log -1 --format=%s "$c")
  echo "$subj" | grep -Eq "$subject_re" || bad_subjects="$bad_subjects ${c:0:7}"
  git log -1 --format=%B "$c" | grep -Eiq '^(co-authored-by|requested by):|generated with \[?claude' && bad_attr="$bad_attr ${c:0:7}"
done
if [ "$count" -eq 0 ]; then
  report SKIP commits "no commits on this branch yet"
elif [ -n "$bad_subjects" ] || [ -n "$bad_attr" ]; then
  [ -n "$bad_subjects" ] && report FAIL commit-subjects "not type(scope): summary with an allowed type and scope:$bad_subjects"
  [ -n "$bad_attr" ] && report FAIL commit-attribution "Co-Authored-By or similar line in:$bad_attr"
else
  report PASS commits "$count commit(s) follow Conventional Commits with no attribution lines"
fi

# 5. Public core functions (UniFFI) touched on this branch
touched=$(
  git diff --no-color -U8 "$base" -- 'crates/*.rs' 'crates/**/*.rs' |
    awk '/^\+\+\+ b\// { file = substr($0, 7) } /uniffi::(export|Record|Enum|Object|Error)/ { print file }' |
    sort -u
)
if [ -n "$touched" ]; then
  report WARN core-contract "UniFFI code changed in: $(echo "$touched" | tr '\n' ' ')- the other person must review"
else
  report PASS core-contract "no UniFFI (public core) code changed"
fi

# 6. Open tasks in active OpenSpec changes
open_list=""
for t in openspec/changes/*/tasks.md; do
  [ -e "$t" ] || continue
  d=$(basename "$(dirname "$t")")
  [ "$d" = archive ] && continue
  n=$(grep -c '^- \[ \]' "$t" || true)
  [ "$n" -gt 0 ] && open_list="$open_list $d($n)"
done
if [ -n "$open_list" ]; then
  report WARN open-tasks "unticked tasks in:$open_list"
else
  report PASS open-tasks "no unticked tasks in active changes"
fi

[ "$fails" -gt 0 ] && exit 1
exit 0
