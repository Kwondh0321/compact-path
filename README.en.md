# compact-path

[한국어](README.md)

Abbreviate long paths while keeping the most useful segments.

A small, dependency-free Python command-line tool that does one job well:
**shorten display paths**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/compact-path.git
cd compact-path
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
compact-path /Users/me/projects/long-name/src/module/file.py --max 32
~~~

Run compact-path --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python compact_path.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
