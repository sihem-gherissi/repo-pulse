from dataclasses import asdict, dataclass
import datetime as dt
import json
from typing import Dict, List, Optional
import urllib.request


@dataclass
class RepoHealth:
    name: str
    url: str
    stars: int
    language: str
    pushed_at: str
    score: int
    missing: List[str]

    def to_dict(self) -> Dict[str, object]:
        return asdict(self)


def fetch_github_repos(username: str, token: Optional[str] = None, per_page: int = 100) -> List[dict]:
    url = f"https://api.github.com/users/{username}/repos?per_page={per_page}&sort=updated"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "repo-pulse/0.1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _days_since(iso_ts: str, now: dt.datetime) -> Optional[int]:
    if not iso_ts:
        return None
    parsed = dt.datetime.fromisoformat(iso_ts.replace("Z", "+00:00"))
    return max(0, (now - parsed).days)


def audit_repos(
    repos: List[dict],
    stale_days: int = 180,
    now: Optional[dt.datetime] = None,
) -> List[RepoHealth]:
    ref_now = now or dt.datetime.now(dt.timezone.utc)
    results: List[RepoHealth] = []

    for repo in repos:
        if repo.get("fork") or repo.get("archived"):
            continue
        score = 0
        missing: List[str] = []

        if (repo.get("description") or "").strip():
            score += 30
        else:
            missing.append("description")

        topics = repo.get("topics") or []
        if topics:
            score += 30
        else:
            missing.append("topics")

        if repo.get("license"):
            score += 25
        else:
            missing.append("license")

        pushed_at = repo.get("pushed_at") or ""
        age = _days_since(pushed_at, ref_now)
        if age is not None and age <= stale_days:
            score += 15
        else:
            missing.append("recent-activity")

        results.append(
            RepoHealth(
                name=str(repo.get("name", "")),
                url=str(repo.get("html_url", "")),
                stars=int(repo.get("stargazers_count", 0)),
                language=str(repo.get("language") or "-"),
                pushed_at=pushed_at[:10] if pushed_at else "-",
                score=score,
                missing=missing,
            )
        )

    results.sort(key=lambda r: (r.score, -r.stars, r.name.lower()))
    return results
