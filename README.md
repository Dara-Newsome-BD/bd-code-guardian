# BD Code Guardian

A proof-of-concept pull-request review bot for Python repositories.

## Purpose

The demo intentionally contains small code-quality issues. Copilot analyzes pull-request diffs and posts a bounded set of actionable inline comments. It never approves or merges pull requests.

## Demo files

- `bd_code_guardian.py` - deliberately suboptimal implementation
- `test_bd_code_guardian.py` - focused tests
- `bd_code_guardian_gold.py` - small gold-standard example

## GitHub Actions review

The workflow runs on pull-request open, reopen, synchronize, and ready-for-review events.

1. GitHub Actions checks out the pull request.
2. The workflow computes a compact diff.
3. Copilot CLI produces JSON findings.
4. `scripts/review_pr.py` posts only comment-only inline review feedback.

## Required secrets and permissions

For the built-in token approach, set workflow permissions:

```yaml
permissions:
  contents: read
  pull-requests: write
  copilot-requests: write
```

For Copilot CLI authentication, configure one supported method:

- Organization policy and `GITHUB_TOKEN`
- A fine-grained PAT with repository access and `Copilot Requests`
- GitHub App integration for comment publishing

The custom GitHub App publishing identity is optional for the initial workflow.

## Custom GitHub App

Create an app named **BD Code Guardian** manually in GitHub settings.

Recommended settings:

- Repository permissions: Metadata: Read; Pull requests: Read and write
- No Contents write, Actions write, Checks write, or Administration permission
- Subscribe to Pull request events only if the app will act as the workflow webhook source
- Webhook URL: leave unset for this workflow-only POC
- Install it only on `Dara-Newsome-BD/bd-code-guardian`

Store these repository secrets:

- `BD_CODE_GUARDIAN_APP_ID`
- `BD_CODE_GUARDIAN_APP_PRIVATE_KEY`

The private key must remain secret. The workflow can mint a short-lived installation token and post comments as the app.
