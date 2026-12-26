# AGENTS.md

Hugo static site (PaperMod theme) deployed to GitLab Pages and GitHub Pages.

## Commands

```bash
# Dev server (drafts + future posts)
hugo server -D -F

# Build (matches CI)
hugo --minify

# New blog post
hugo new post/my-post-title.md
```

## Setup

Theme is a git submodule — must be initialized before building:

```bash
git submodule update --init --recursive
```

Use Hugo **0.172.4** for local builds. Both `.gitlab-ci.yml` and `.github/workflows/hugo.yml` install the standard Linux amd64 package.

## Content

- Posts go in `content/post/` (not `posts/`).
- Post archetype (`archetypes/post.md`) sets `draft: true`, `showtoc: true`, empty `tags[]` and `summary`.
- No custom layouts — all rendering comes from the PaperMod theme in `themes/PaperMod/`.
- Static images go in `static/` (referenced as `/images/foo.jpg` in content).

## Config

- Site config is `hugo.toml`.
- `hugo.toml` sets the canonical URL. GitHub Actions builds with its own `--baseURL` for navigation and assets, then runs `scripts/canonicalize_mirror.py` for discovery metadata.
- PaperMod builds its search index from the home page's JSON output.

## CI/CD

- **GitLab CI** (`.gitlab-ci.yml`): `pages` job deploys on default branch; `test` job validates builds on all other branches.
- **GitHub Actions** (`.github/workflows/hugo.yml`): mirrors deployment to GitHub Pages on push to `main`.
- Both install Hugo from the same pinned version. Keep them in sync when upgrading.
