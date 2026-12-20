import argparse
import os
import sys
from typing import List, Optional

from .audit import audit_repos, fetch_github_repos
from .reporters import format_json, format_markdown, format_table


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="repo-pulse", description="Audit GitHub repository hygiene.")
    parser.add_argument("username", help="GitHub username to audit.")
    parser.add_argument("--format", choices=["table", "markdown", "json"], default="table")
    parser.add_argument("--only-issues", action="store_true", help="Show only repositories with score < 100.")
    parser.add_argument("--stale-days", type=int, default=180)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN")
    raw_repos = fetch_github_repos(args.username, token=token)
    items = audit_repos(raw_repos, stale_days=args.stale_days)
    if args.only_issues:
        items = [item for item in items if item.score < 100]

    if args.format == "markdown":
        print(format_markdown(items))
    elif args.format == "json":
        print(format_json(items))
    else:
        print(format_table(items))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
