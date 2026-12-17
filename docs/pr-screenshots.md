# How to add screenshots to a pull request

Pictures live on one never-merged branch per repo named `pr-screenshots`, in a folder per PR:
`pr-<number>/<page>-<width>-<light|dark>.png` (for example `pr-17/home-390-dark.png`).
Check every picture first: no token, key or private data. In a public repo the pictures are public.

```sh
# once per repo: a second work tree (your PR branch stays untouched), then an empty branch in it
git worktree add --detach ../shots && cd ../shots
git switch --orphan pr-screenshots && git commit --allow-empty -m "pr-screenshots" && git push -u origin pr-screenshots
# per PR: (branch exists) add the pictures and push
git -C ../shots pull origin pr-screenshots   # second and later PRs
mkdir -p ../shots/pr-<n> && cp /path/home-390-dark.png ../shots/pr-<n>/
cd ../shots && git add pr-<n> && git commit -m "pr-<n> screenshots" && git push origin pr-screenshots && git rev-parse HEAD
```

Put each picture in the PR body, under `## Screenshots`, with a link pinned to that commit (`<sha>` is the hash printed by the last command):

```md
![home, 390 px, dark, shows commit abc1234](https://github.com/caboose-ai/<repo>/blob/<sha>/pr-<n>/home-390-dark.png?raw=true)
```

Take new pictures when new commits change the look. Nothing visible changed? Write `No visible change: <reason>` instead.
The `pr-screenshots.yml` workflow can check this on a PR: see [the workflow](../.github/workflows/pr-screenshots.yml).
