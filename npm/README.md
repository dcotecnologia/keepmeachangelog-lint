# keepmeachangelog (npm)

Linter for changelogs following [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/).

The Python linter ([`keepmeachangelog`](https://pypi.org/project/keepmeachangelog/)) ships
**inside this package**, so the version you install is the version that runs. Nothing is
downloaded and it works offline. It only needs **Python 3.11 or newer** on your `PATH`
(`python3` or `python`); set `KEEPMEACHANGELOG_PYTHON` to use a specific interpreter.

```sh
npx keepmeachangelog .        # also: bunx keepmeachangelog . / yarn dlx keepmeachangelog .
```

In a Node project:

```sh
npm i -D keepmeachangelog
```

```json
{ "scripts": { "changelog:lint": "keepmeachangelog --version-from package.json ." } }
```

## Options

| Option | What it does |
| --- | --- |
| `--config FILE` | TOML config file |
| `--validation-depth N` | only validate the newest N released versions |
| `--version X` | require a changelog entry for version X |
| `--version-from FILE` | like `--version`, read from a `package.json` or `pyproject.toml` |
| `--fix` | rewrite the files in canonical format |
| `--format text\|github` | `github` prints workflow annotations, shown inline on pull requests |

`keepmeachangelog version` prints the version. Exit codes: `0` valid, `1` problems found or file
unreadable, `2` invalid config. With no arguments it lints `CHANGELOG.md`; a directory means the
`CHANGELOG.md` inside it.

## What it checks

- `# Changelog` title; `## [x.y.z] - YYYY-MM-DD` (valid SemVer and date, optional `[YANKED]`) or `## [Unreleased]` first
- latest version first, no duplicate versions, link references `[x.y.z]: <url>`
- only the Keep a Changelog sections (`Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`), none empty or duplicated
- the same release rules as `mindsers/changelog-reader-action`

## In GitHub Actions

```yaml
- run: npx keepmeachangelog --format github --version-from package.json .
```

See the [main README](https://github.com/dcotecnologia/keepmeachangelog-lint#readme) for the full rules, config file and pre-commit usage.

## License

[MIT](LICENSE)
