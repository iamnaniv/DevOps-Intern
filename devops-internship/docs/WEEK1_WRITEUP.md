# Week 1: Git Workflow + Branching

> Replace every `TODO` with your own explanation and add your screenshots. Explaining in your own words is part of the task.

## Command cheat sheet (do these in YOUR repo, so the PRs and history show on GitHub)

```bash
# Setup
git init && git add . && git commit -m "chore: initial Flask app"
git branch -M main
git remote add origin https://github.com/<your-username>/devops-internship.git
git push -u origin main

# 1. Feature branch + pull request
git switch -c feature/health-endpoint
# make a small change, then:
git add app.py && git commit -m "feat: add /health endpoint"
git push -u origin feature/health-endpoint
# open a PR on GitHub, review, and merge it
git switch main && git pull

# 2. Deliberate merge conflict
git switch -c feature/a main
# edit the "/" route message in app.py one way
git commit -am "feat: change index message (version A)"
git switch -c feature/b main
# edit the SAME line a different way
git commit -am "feat: change index message (version B)"
git switch main && git merge feature/a        # fast-forward, fine
git merge feature/b                           # CONFLICT
git status                                    # shows both modified
# open app.py, fix the <<<<<<< ======= >>>>>>> markers
git add app.py && git commit -m "merge: resolve conflict between feature/a and feature/b"

# 3. Rebase
git switch -c feature/c main
git commit --allow-empty -m "feat: work on feature c"   # or make a real small change
git switch main
# add another commit on main (e.g. edit README), then:
git switch feature/c
git log --oneline --graph --all               # BEFORE (screenshot)
git rebase main
git log --oneline --graph --all               # AFTER (screenshot)
git push --force-with-lease -u origin feature/c
```

Tip: `scripts/week1_git_practice.sh` replays the conflict and rebase in a throwaway folder so you can watch what happens before doing it in your real repo.

---

## 1. Feature branches and pull requests

**What I did:** TODO

**Screenshot:** TODO

**What I learned:** TODO (hint: why branches keep `main` stable, why PRs enable review)

## 2. Creating and resolving a merge conflict

**How I caused it:** TODO (two branches edited the same line)

**Screenshot of the conflict markers:** TODO

**How I resolved it:** TODO

**Screenshot after resolving:** TODO

## 3. Rebase

**Screenshot of `git log --graph` before:** TODO

**Screenshot of `git log --graph` after:** TODO

**What changed:** TODO (hint: rebase replays my commits on top of the latest `main`, so the commits get new hashes and the history is linear. Merge instead keeps the original commits and adds a merge commit.)

**When I would use rebase vs merge:** TODO

**Rule I follow:** never rebase commits that others already pulled (shared branches).
