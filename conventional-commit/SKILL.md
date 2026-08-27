-----
name: conventional-commit
description: Use the skill when you want to generate conventional commit messages for your code changes. This skill can be used to create commit messages that follow best practices and conventions, making it easier to understand the purpose of the changes made in the codebase.
-----

# conventional-commit

## Workflow

Follow these steps:

1. Run `git status` to review changed files
2. Run `git diff --cached` to inspect changes
3. Construct commit message using Conventional Commits format
4. Execute commit command automatically

## Commit Message Structure

<type>(scope): description

Types: feat|fix|docs|style|refactor|perf|test|build|ci|chore

## Examples

- feat(parser): add ability to parse arrays
- fix(ui): correct button alignment
- docs: update README with usage instructions
