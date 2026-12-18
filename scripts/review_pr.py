import json
import os
import subprocess
import sys
import urllib.request


def github_request(token, method, path, payload=None):
    url = f"https://api.github.com{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "bd-code-guardian",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8")) if response.readable() else {}


def load_findings(path):
    with open(path, "r", encoding="utf-8") as handle:
        payload = json.load(handle)
    return payload if isinstance(payload, list) else payload.get("findings", [])


def validate_finding(finding):
    required = ("path", "line", "message")
    if not isinstance(finding, dict):
        return False
    if not all(finding.get(key) for key in required):
        return False
    if not isinstance(finding["line"], int) or finding["line"] < 1:
        return False
    if finding["path"].startswith("/") or ".." in finding["path"].split("/"):
        return False
    return len(finding["message"].strip()) > 20


def main():
    repository = os.environ["GITHUB_REPOSITORY"]
    pull_number = os.environ["PR_NUMBER"]
    token = os.environ["GITHUB_TOKEN"]
    findings_file = os.environ.get("FINDINGS_FILE", "copilot-findings.json")
    findings = load_findings(findings_file)

    base_sha = subprocess.run(
        ["git", "rev-parse", "HEAD^"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    head_sha = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()

    accepted = []
    seen = set()
    for finding in findings:
        if not validate_finding(finding):
            continue
        key = (finding["path"], finding["line"], finding["message"].strip())
        if key in seen:
            continue
        seen.add(key)
        accepted.append(finding)
        if len(accepted) == 5:
            break

    if not accepted:
        return

    comments = [
        {
            "path": finding["path"],
            "line": finding["line"],
            "side": "RIGHT",
            "body": finding["message"].strip(),
        }
        for finding in accepted
    ]
    github_request(
        token,
        "POST",
        f"/repos/{repository}/pulls/{pull_number}/reviews",
        {
            "commit_id": head_sha,
            "body": "BD Code Guardian found actionable issues in this pull request.",
            "event": "COMMENT",
            "comments": comments,
        },
    )


if __name__ == "__main__":
    main()
