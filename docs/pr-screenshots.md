# Screenshots in a pull request
One never-merged branch `pr-screenshots` per repo, one folder per PR: `pr-<n>/<page>-<width>-<light|dark>.png`. Check each picture for tokens, keys and private data first (public repos show them to everyone).
```sh
git worktree add --detach ../shots && cd ../shots   # once per repo, then:
git switch --orphan pr-screenshots && git commit --allow-empty -m init && git push -u origin pr-screenshots
git pull origin pr-screenshots; mkdir -p pr-<n>; cp /path/home-390-dark.png pr-<n>/   # later PRs start here
git add pr-<n> && git commit -m "pr-<n> screenshots" && git push origin pr-screenshots && git rev-parse HEAD
```
In the PR body under `## Screenshots`: `![home, 390 px, dark, commit abc1234](https://github.com/caboose-ai/<repo>/blob/<sha>/pr-<n>/home-390-dark.png?raw=true)`
No visible change? Write `No visible change: <reason>`. Check: [pr-screenshots.yml](../.github/workflows/pr-screenshots.yml).
