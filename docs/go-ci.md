# go-ci: shared Go CI and coverage check

Call it from a repo with `uses: caboose-ai/.github/.github/workflows/go-ci.yml@main`.

Checks: gofmt, vet, `go test -race -coverprofile`, build, govulncheck.

Coverage:
- The job summary shows the total statement coverage %.
- On a pull request, the job also measures the base commit and fails when
  coverage drops by more than `max-drop` points (default 0.5).
- If the base commit has no go.mod in `working-directory`, or its tests fail,
  the comparison is skipped: the job only prints a warning and does not fail
  because of it. The fixed floor still applies.
- `coverage-floor` and `max-drop` must be numbers (for example `90` or `0.5`).
  Any other value fails the coverage step with a clear message.
- `coverage-floor` sets a fixed minimum, for example `"90"`. Use it once a repo
  reaches its target. Empty means no fixed floor.
- `working-directory` is for repos where go.mod is not in the root.

Example:

    jobs:
      ci:
        uses: caboose-ai/.github/.github/workflows/go-ci.yml@main
        with:
          working-directory: tools/gen-data
          coverage-floor: "90"
