# Developer Workspace CLI

A local project readiness checklist. Inspects expected project files, optionally checks the presence of developer executables, and prints JSON for onboarding or CI. Does not install software, execute commands, inspect secrets, or modify the workspace.

## Usage

Python 3.9+; standard library only.

```sh
python workspace.py . --require README.md --require LICENSE --tool git
python -m unittest -v
```

## Development

Run `python -m unittest -v`. Tests are provided; execution has not yet been verified for this initial publication. Review limitations before real-world use.

Issues and pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Maintainer: Kim Angelo Tanong (Kim Tanong) — https://kimangelotanong.pages.dev/

[MIT License](LICENSE).
