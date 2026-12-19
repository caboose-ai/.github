## What and why

<!-- One or two sentences. Link the issue if there is one. -->

## How it was verified

<!-- Tests run, commands run, what was checked by hand. "Not verified" is an acceptable answer; silence is not. -->

## Screenshots

<!--
Required when this PR changes anything a person sees: a page, a screen, CLI or TUI output, a Discord or email message.
- Show before and after when there was a before.
- Phone width (390 px) first, then desktop. Light and dark when the app has both.
- Label each picture: page, width, light or dark, and the commit it shows.
- How to add the pictures: https://github.com/caboose-ai/.github/blob/main/docs/pr-screenshots.md
If nothing visible changes, delete this comment and write one line:
No visible change: <reason>
An empty section is not allowed. Take the pictures again when new commits change the look.
-->

## Deploy impact

- [ ] No deploy needed
- [ ] Needs a new image tag (`vX.Y.Z-caN`, never a reused one) and a manifest bump
- [ ] Needs a secret or config change outside the repo (say which, never the value)
- [ ] Changes data on a PVC or a schema (back up first; see `k3s-local-release`)
