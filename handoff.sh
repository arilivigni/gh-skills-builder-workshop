#!/usr/bin/env bash
# Hand-off from Phase I (quick chat) to Phase II (project session).
# Stage Tailspin Toys (MIT) locally. Bootstrap owns remote setup and push.
#
# Usage:
#   ./handoff.sh <owner> <approved-repo-name> [parent-dir]
#   ./handoff.sh --dry-run <owner> <approved-repo-name> [parent-dir]   # local only: no GitHub repo, no push
set -euo pipefail

if [[ "${1:-}" == "--dry-run" ]]; then shift; fi
if [[ $# -lt 2 || $# -gt 3 ]]; then
  echo "Usage: $0 [--dry-run] <owner> <approved-repo-name> [parent-dir]" >&2
  exit 2
fi

owner=$1
name=$2
parent=${3:-$HOME/src/workshop-demo}
starter=https://github.com/github-samples/tailspin-toys.git

if [[ "$name" == skills-* ]]; then
  echo "Use the name without the skills- prefix; learner copies get it automatically." >&2
  exit 1
fi
if [[ ! "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
  echo "Repository name must be lowercase and hyphenated: $name" >&2
  exit 1
fi

echo "Local only (with or without --dry-run). No GitHub repository will be created or pushed."
mkdir -p -- "$parent"
cd -- "$parent"
if [[ -e "$name" || -L "$name" ]]; then
  echo "$parent/$name already exists. Pick another parent dir or remove it first." >&2
  exit 1
fi

tmp=$(mktemp -d "${TMPDIR:-/tmp}/tailspin.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
git clone --quiet --depth 1 "$starter" "$tmp/src"

mkdir "$name"
cd "$name"
git init --quiet

# Drop the upstream issue sources and the self-deleting workflow that seeds
# them (the exercise's Step 0 opens its own issue), the upstream maintainer
# triage workflow and its lock file, and CODEOWNERS that points at the
# upstream team.
rsync -a \
  --exclude '.git/' \
  --exclude '.github/bootstrap-issues/' \
  --exclude '.github/workflows/bootstrap-issues.yml' \
  --exclude '.github/workflows/weekly-workshop-triage.*' \
  --exclude '.github/aw/' \
  --exclude '.github/CODEOWNERS' \
  "$tmp/src/" ./

upstream_sha=$(git -C "$tmp/src" rev-parse --short HEAD)
git add -A
git commit --quiet -m "Add Tailspin Toys starter app (MIT) from github-samples/tailspin-toys@$upstream_sha"
git branch -M main

echo "Local starter: $PWD (no remote)."
echo "Proposed target only: $owner/$name. Bootstrap must verify the owner and ask before creation and push."
echo "Next: open this folder as a project in the Copilot app, start a session on main (Interactive, Auto), and paste Prompt 2."
