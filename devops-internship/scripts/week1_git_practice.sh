#!/usr/bin/env bash
# Replays the Week 1 exercise (conflict + rebase) in a THROWAWAY repo so you can
# see what each command does. Do the real exercise in your own repo for screenshots.
set -euo pipefail

DIR="$(mktemp -d)/git-practice"
mkdir -p "$DIR" && cd "$DIR"
git init -q -b main
git config user.name "Practice User"
git config user.email "practice@example.com"

echo 'message = "hello"' > app.txt
git add app.txt && git commit -q -m "chore: initial commit"

echo; echo "=== 1. Two branches edit the SAME line ==="
git switch -q -c feature/a
echo 'message = "hello from A"' > app.txt
git commit -qam "feat: message from A"
git switch -q main
git switch -q -c feature/b
echo 'message = "hello from B"' > app.txt
git commit -qam "feat: message from B"

echo; echo "=== 2. Merge A (fine), then merge B (conflict) ==="
git switch -q main
git merge -q feature/a
git merge feature/b || true
echo "--- conflict markers in app.txt ---"
cat app.txt

echo; echo "=== 3. Resolve by choosing a final value, then commit ==="
echo 'message = "hello from A and B"' > app.txt
git add app.txt
git commit -q -m "merge: resolve conflict between feature/a and feature/b"
git log --oneline --graph

echo; echo "=== 4. Rebase demo ==="
git switch -q -c feature/c
echo "c work" > c.txt && git add c.txt && git commit -q -m "feat: work on c"
git switch -q main
echo "main moved on" > main.txt && git add main.txt && git commit -q -m "chore: main moves ahead"
git switch -q feature/c
echo "--- BEFORE rebase ---"
git log --oneline --graph --all
git rebase main
echo "--- AFTER rebase (feature/c commit replayed on top of main, new hash) ---"
git log --oneline --graph --all

echo; echo "Practice repo left at: $DIR"
