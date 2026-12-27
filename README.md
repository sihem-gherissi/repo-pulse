# repo-pulse

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Zero-dependency Python CLI that audits a GitHub user's public repositories and reports health scores based on description, topics, license, and push recency. Outputs terminal tables, Markdown reports, or JSON.

## Checks

| Check | Weight | Condition |
| --- | --- | --- |
| Description | 30 | Non-empty repository description |
| Topics | 30 | At least one GitHub topic assigned |
| License | 25 | SPDX license detected on the repository |
| Activity | 15 | Pushed within the last 180 days |

## Installation

Install the package locally from the repository root (defined in `pyproject.toml`):

```bash
pip install -e .
```

## Usage

```bash
PYTHONPATH=src python3 -m repo_pulse sihem-gherissi --format markdown
PYTHONPATH=src python3 -m repo_pulse sihem-gherissi --format json
PYTHONPATH=src python3 -m repo_pulse sihem-gherissi --only-issues
```

## Development

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE) for details.
