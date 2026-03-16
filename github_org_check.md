# GitHub Organization Migration Troubleshooting Checklist

A direct operational guide for Cloudflare Pages and GitHub org migration scenarios. Keep this as a client-facing runbook for incident response and handoff.

## 1. Validate source and target repository state

- Confirm repo exists at `org/repo` after migration.
- Ensure repo is not archived, disabled, or in a security policy block state.
- Confirm default branch exists and matches the Page's configured branch.

## 2. Evaluate Cloudflare Pages integration state

- Open Cloudflare Pages project; inspect connected Git provider status.
- Reauthorize GitHub integration and explicitly add the organization.
- Confirm the GitHub repo is listed under `Connected Accounts` and `Repository`.

## 3. GitHub org selector and permission underflow

- If repo is missing from dropdown: toggle org view and refresh.
- Validate GitHub App access in org settings: Cloudflare Pages app must be installed and scoped to repo.
- Check GitHub SSO enforcement for organization members; re-enable Cloudflare app for the org.

## 4. Deployment setup failure triage

- Check build settings in Pages (branch, build command, output directory).
- Check CI log for failing clone/prune operation due to permission or branch mismatch.
- Verify repository GitHub Actions / pipeline statuses (if in use) report success.

## 5. Common configuration salt checks

- Repo path may still reference old user namespace (if migration was via import).
- Update any custom manifest JSON, `.github/workflows`, or deployment scripts with new org path.
- Confirm environment variables and secrets required for builds are present in target org.

## 6. Post-migration verification

- Push a small change (docs change is enough) to the deployment branch.
- Confirm a Pages build is triggered and route status is `published`.
- Test site URL (pages.dev and custom domain) with `curl -I` and check `200/301` status.

## 7. Escalation checklist

- If problem persists, collect:
  - Cloudflare account + Pages project
  - GitHub org/repo and branch
  - Deployment attempt IDs, relevant timestamps
  - Cloudflare Pages build logs / error messages
- Open support ticket with Cloudflare support and attach the above dump.

