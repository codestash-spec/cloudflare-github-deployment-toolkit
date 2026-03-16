# Cloudflare GitHub Deployment Toolkit

> A compact toolkit for Cloudflare Pages and GitHub deployment diagnostics. Ideal for freelance engineers, DevOps consultants, and infrastructure auditors.

## Overview

This toolkit provides:
- a lightweight Python diagnostic script (`cf_pages_check.py`)
- Cloudflare Pages org migration troubleshooting runbook (`github_org_check.md`)
- custom domain DNS checklist (`dns-checklist.md`)
- real sample output (`example-output.txt`)

Use it for quick configuration validation, pre-release checks, and client triage interviews.

## Use Cases

- GitHub org migration validation
- Cloudflare Pages site onboarding problems
- branch/repo connectivity checks
- custom domain and SSL/TLS troubleshooting
- CI/CD deployment configuration review

## Features

- PASS/WARNING/FAIL checklist output
- branch and domain sanity checks
- build settings and migration hints
- structured operational recommendations
- no Cloudflare API keys required

## Files

- `README.md`
- `cf_pages_check.py`
- `github_org_check.md`
- `dns-checklist.md`
- `example-output.txt`
- `requirements.txt`
- `.gitignore`
- `LICENSE`

## Usage

Clone and run:

```bash
git clone https://github.com/yourusername/cloudflare-github-deployment-toolkit.git
cd cloudflare-github-deployment-toolkit
python cf_pages_check.py --project my-site --repo org/my-site --branch main --domain www.example.com
```

Export text report:

```bash
python cf_pages_check.py --project my-site --repo org/my-site --branch main --domain www.example.com --report deployment-report.txt
```

Export JSON report:

```bash
python cf_pages_check.py --project my-site --repo org/my-site --branch main --domain www.example.com --json deployment-report.json
```

Arguments:
- `--project` Cloudflare Pages project name
- `--repo` GitHub repository path (`org/repo`)
- `--branch` deployment branch
- `--domain` optional custom domain (e.g. `www.example.com`)
- `--report` optional plaintext report filename
- `--json` optional JSON report filename

## Example output

Look at `example-output.txt` for formatted PASS/WARNING/FAIL output, summary counts, and recommendations.

## Operational notes

- Designed as a diagnostic aide; not a deployment engine.
- Keep runbook sections updated as Cloudflare and GitHub APIs evolve.
- Use during onboarding, incident triage, and customer handoffs.

## Disclaimer

This toolkit is a diagnostic and checklist resource, not a service provider or API automation package. It does not modify Cloudflare or GitHub entities directly.

## Author

João Moreira
DevOps | Linux System Administrator | Cloudflare | Infrastructure Troubleshooting
