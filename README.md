# Developer Workspace CLI

[![PyPI version](https://img.shields.io/pypi/v/developer-workspace-cli)](https://pypi.org/project/developer-workspace-cli/) [![Package checks](https://github.com/kimtanong/developer-workspace-cli/actions/workflows/package.yml/badge.svg?branch=main)](https://github.com/kimtanong/developer-workspace-cli/actions/workflows/package.yml)

[![Tests](https://github.com/kimtanong/developer-workspace-cli/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kimtanong/developer-workspace-cli/actions/workflows/tests.yml)

A local project readiness checklist. Inspects expected project files, optionally checks the presence of developer executables, and prints JSON for onboarding or CI. Does not install software, execute commands, inspect secrets, or modify the workspace.

## Install from PyPI

```sh
python -m pip install developer-workspace-cli
```

[Public PyPI distribution](https://pypi.org/project/developer-workspace-cli/) · Initial published version: 0.2.0.

## Try it in a minute

Try a disposable local workspace:

```sh
mkdir workspace-demo
printf '# Demo\n' > workspace-demo/README.md
workspace-check workspace-demo --require README.md
```

The JSON output should contain `ready: true`. Add `--require LICENSE` to see a missing-file check. No files are modified by the checker.

## Install from source

From a cloned repository in a virtual environment:

```sh
python -m pip install .
workspace-check . --require README.md --require LICENSE --tool git
```

Versioned distributions are available from [GitHub Releases](https://github.com/kimtanong/developer-workspace-cli/releases) after package checks succeed.

## Usage

Python 3.9+; standard library only.

```sh
python workspace.py . --require README.md --require LICENSE --tool git
python -m unittest -v
```

## Development

Run `python -m unittest -v`. CI runs the unit tests on Python 3.11, 3.12 and 3.14; see the live status badge above. Review limitations before real-world use.

Issues and pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Maintainer: Kim Angelo Tanong (Kim Tanong) — https://kimangelotanong.pages.dev/

[MIT License](LICENSE).
