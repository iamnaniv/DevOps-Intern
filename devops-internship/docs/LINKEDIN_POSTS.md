# LinkedIn Post Drafts

Each post needs: what you built, one thing that broke or surprised you, what you learned, the repo link, and the tag **@SkillAudit.ai**. Edit these so they reflect what actually happened to you.

---

## Week 1: Git Workflow + Branching

This week at @SkillAudit.ai I practised the Git workflow real teams use daily: feature branches, pull requests, merge conflicts and rebasing.

I deliberately created a merge conflict by editing the same line on two branches, then resolved it by hand. The biggest lesson: rebase rewrites history to keep it linear, while merge preserves it. Both have their place.

Repo and write-up: <your-repo-link>

#Git #DevOps #LearningInPublic

---

## Week 2: Dockerise an Application

Week 2 at @SkillAudit.ai: I containerised a Flask app with Docker so it runs the same on any machine.

Key takeaways: copy requirements before code for layer caching, use a .dockerignore, and run as a non-root user. I confirmed the container actually serves traffic with curl, not just that it builds.

Repo: <your-repo-link>

#Docker #DevOps #Containers

---

## Week 3: CI/CD Pipeline

Week 3 at @SkillAudit.ai: I set up a GitHub Actions pipeline that runs tests and builds the Docker image on every push.

TODO: mention one failure you hit before it went green (YAML indentation, a missing dependency, etc.). Seeing the green check after fixing it was very satisfying.

Repo: <your-repo-link>

#CICD #GitHubActions #DevOps

---

## Week 4: Docker Compose Multi-Service Stack

Week 4 at @SkillAudit.ai: one command (`docker compose up`) now starts a web app, a Postgres database and an nginx reverse proxy that all talk to each other.

Used depends_on with a database healthcheck so the app only starts once Postgres is ready, plus a shared network so services reach each other by name.

Repo: <your-repo-link>

#DockerCompose #DevOps #Postgres
