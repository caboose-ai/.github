# go-ci: shared Go CI and coverage check

Call it from a repo with `uses: caboose-ai/.github/.github/workflows/go-ci.yml@main`.

Jobs: `test` (gofmt, vet, `go test -race`, build), `slow` (only when `slow-tests` is set), `coverage` (merge, summary, checks), `vuln` (govulncheck).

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
- `test-timeout` is the `go test -timeout` of the test job: a Go duration such
  as `10m` or `1h30m` (default `10m`). It is passed in an environment variable
  and checked first: a value that is not a Go duration fails the job with a
  clear message.
- `slow-tests` is a Go test name regex (for example `TestReplay`) for suites
  that are too slow with `-race`. Empty (default) changes nothing. When set,
  the test job skips them (`go test -skip`) and a separate `slow` job runs only
  them, without `-race`, with `slow-test-timeout` (default `30m`, checked the
  same way). Coverage still counts both: the `coverage` job merges the two
  profiles. The base commit comparison then runs all tests without `-race`
  with the slow timeout.
- `tmpdir` sets `TMPDIR` for the test steps (test, slow). Empty (default)
  changes nothing. Use `/dev/shm` for suites that depend on the order a
  filesystem lists a folder: tmpfs lists the newest entry first, ext4 (the
  runner `/tmp`) does not. It must be an absolute path made of letters, digits,
  `.`, `_` and `-`. When it is set, `GOTMPDIR` is set to the runner temp folder, so the Go build and coverage files stay on disk (`/dev/shm` is small).
- `working-directory` is for repos where go.mod is not in the root.

Example:

    jobs:
      ci:
        uses: caboose-ai/.github/.github/workflows/go-ci.yml@main
        with:
          working-directory: tools/gen-data
          coverage-floor: "90"
