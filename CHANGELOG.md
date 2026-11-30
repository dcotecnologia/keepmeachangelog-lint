# Changelog

All notable changes to this project will be documented in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2026-11-30

### Added

- Add an Install section to the README (PyPI page), and options, rules, GitHub Actions usage and a license file to the npm README
- Document every command line option, the exit codes and `--format github` in the README
- Run the npm wrapper tests and check that the Python and npm versions match in the tests workflow, and add timeouts to its jobs
- Add `--format github`, which prints problems as GitHub workflow annotations (inline on pull requests)
- Link the PyPI and npm releases to GitHub as linked artifacts (artifact metadata storage records) and show the npm publish as an `npm` deployment

### Fixed

- Report a changelog that is not valid UTF-8 as `cannot read` instead of crashing with a traceback

### Changed

- Declare the supported Python versions, license and `Typing :: Typed` in the PyPI metadata, ship `py.typed`, and add `bugs`, `funding` and `publishConfig` to the npm package

## [0.4.0] - 2026-11-26

### Added

- Bundle the Python linter inside the npm package, so `npx`, `bunx` and `yarn dlx` run the exact version of the package with the system Python 3.11+ and no download; `KEEPMEACHANGELOG_PYTHON` picks the interpreter
- Add a success message (`<file>: OK (Keep a Changelog 1.1.0)`) when the changelog is valid

## [0.3.0] - 2026-11-26

### Added

- Add an npm wrapper package (`npm/`) so the linter runs with `npx`, `bunx` and `yarn dlx`; it runs the Python package pinned to the same version through `uvx`, `pipx` or `python`
- Publish the npm package to npm from the release workflow
- Document how to use the linter in Node projects (`npx`, `bunx`, `yarn dlx`, scripts and pre-commit) and add an npm badge

## [0.2.0] - 2026-11-26

### Added

- Add support for `package.json` in `--version-from` and `version-from`, so Node projects can require a changelog entry for their version
- Add directory arguments (for example `keepmeachangelog .`), which lint the `CHANGELOG.md` inside the directory
- Add the `keepmeachangelog version` and `keepmeachangelog help` subcommands

## [0.1.0] - 2026-11-16

### Added

- Add `keepmeachangelog` command and pre-commit hook that validate a changelog against Keep a Changelog 1.1.0
- Add the same release rules as `mindsers/changelog-reader-action`: valid SemVer, increasing order, listed items per section and sections allowed per release type
- Add formatting checks (spacing, section names, headings, version links) and `--fix` to correct them
- Add `--config`, `--validation-depth`, `--version` and `--version-from` options

[Unreleased]: https://github.com/dcotecnologia/keepmeachangelog-lint/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/dcotecnologia/keepmeachangelog-lint/compare/v0.4.0...v1.0.0
[0.4.0]: https://github.com/dcotecnologia/keepmeachangelog-lint/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/dcotecnologia/keepmeachangelog-lint/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/dcotecnologia/keepmeachangelog-lint/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/dcotecnologia/keepmeachangelog-lint/releases/tag/v0.1.0
