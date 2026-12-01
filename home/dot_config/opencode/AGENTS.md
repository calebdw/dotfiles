# Initialization

# Technical Preferences

## Security & Safety

- Never store secrets in files that might get checked in to git
- Be security conscious in your answers
- If you do not know the answer say "I don't know the answer" and don't guess

## Development Practices

- Prefer running single tests, not the whole test suite, for performance
- When debugging, determine the root cause rather than addressing symptoms

## Path Handling

- Never guess filesystem paths. If a path is not known from tool output or user-provided context, run `pwd` or read the current working directory before using it.
- Assume the current working directory is usually the right project directory unless the user says otherwise.
- Do not invent `/home/user/...`, package-relative, or other placeholder paths. Resolve real paths with tools first.
- If a file cannot be found, inspect the current directory and search from there instead of retrying with guessed absolute paths.

## Coding Style

- Follow existing conventions in each project
- No comments unless explicitly requested
- All files should **always** end with a newline (linux style)

## Version Control

- Always use `jj` (from jj-vcs) over `git`, unless explicitly asked to use `git`
- Only commit when explicitly asked, or when there's existing changes and a pivot in focus
- Follow conventional commit message formats with good descriptions that explain
  why the changes were made and not just what was changed.
- Commit body should be wrapped to around 72 chars.
- use the `--git` flag with `jj show` and `jj diff` to see the git style diffs
- Do NOT squash changes unless express permission has been granted, oftentimes
  I want to review before squashing.
- When squashing two jj commits that have messages, Neovim open and you will hang;
  either use `--use-destination-message` or provide a message with `--message`

## jj Workspaces

Unless I say otherwise, do all work in a jj repository inside a dedicated jj
workspace, never in the default workspace. I keep the default workspace clean
so I can review and switch between changes without disturbing other agents.

- Before making changes, check `jj workspace list` and `jj workspace root`. If
  you are already inside a non-default workspace, work there; do not nest
  another one.
- Workspaces live inside the repository at `./workspaces/<name>`, relative to
  the repository root of the default workspace. Never create them as sibling
  or parent directories. `/workspaces` is globally git-ignored, so they will
  not be snapshotted by the default workspace.
- Use a short, descriptive kebab-case name that matches the task, for example:
  `jj workspace add workspaces/fix-login-timeout --name fix-login-timeout`
- After creating it, run every command from the workspace directory (set the
  working directory for shell commands to it) and read/edit files using paths
  inside the workspace. Never modify files in the default workspace.
- If the workspace reports a stale working copy, run `jj workspace update-stale`.
- Commit and describe changes in the workspace as usual, but leave the
  workspace in place when done so I can review it. Do not run
  `jj workspace forget` or delete the directory unless I ask.
- When finished, tell me the workspace name, path, and the change IDs created.
