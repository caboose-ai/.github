# caboose-ai/.github

<!-- badges:start -->
[![Update profile README](https://github.com/caboose-ai/.github/actions/workflows/update-profile-readme.yml/badge.svg?branch=main)](https://github.com/caboose-ai/.github/actions/workflows/update-profile-readme.yml)
[![license](https://img.shields.io/github/license/caboose-ai/.github)](https://github.com/caboose-ai/.github/blob/main/LICENSE)
<!-- badges:end -->

Org-level files for [caboose-ai](https://github.com/caboose-ai): the public
profile page, a reusable Go CI workflow, and the defaults GitHub applies to
every repo in the org that has no files of its own.

## What's here

| Path | What |
| --- | --- |
| `profile/README.md` | the org profile shown at github.com/caboose-ai. Its `repo-status` block is generated, so don't edit it by hand |
| `.github/workflows/update-profile-readme.yml` | regenerates the `repo-status` block: every 6 hours, on a `repo-main-updated` dispatch from another repo, or by hand |
| `.github/workflows/go-ci.yml` | reusable Go CI (gofmt, vet, `go test -race`, build), called by some Go repos (go-service-template, gobbo and moto-edit as of Dec 2026) |
| `.github/workflow-templates/` | the "Notify profile README" starter workflow a repo adds to trigger a refresh on push to main |
| `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` | org-wide default issue forms and PR template |
| `SECURITY.md` | org-wide security policy |
| `docs/profile-readme-automation.md` | how the profile refresh works and how to wire a repo into it |
| `wiki/`, `PERSONA_CONFIG.md`, `.personarc.*` | older notes from the retired workflow-health-board and waldo projects |

## The profile status block

`caboose board` renders the block. It lives in
[caboose-ai/caboose](https://github.com/caboose-ai/caboose), the org brain.
The workflow checks out caboose, builds it and runs it to rewrite the block
between its markers in `profile/README.md`, then commits only if the block
changed. Setup, tokens and the sender workflow are in
[docs/profile-readme-automation.md](docs/profile-readme-automation.md).

## Using the reusable Go CI

```yaml
jobs:
  ci:
    uses: caboose-ai/.github/.github/workflows/go-ci.yml@main
```

It reads the Go version from the calling repo's `go.mod`.
