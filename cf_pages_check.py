#!/usr/bin/env python3
"""Cloudflare Pages + GitHub deployment diagnostic helper."""

import argparse
import json
import textwrap


def parse_args():
    parser = argparse.ArgumentParser(
        description="Run Cloudflare Pages diagnostic checks against GitHub repo settings."
    )
    parser.add_argument("--project", required=True, help="Cloudflare Pages project name")
    parser.add_argument("--repo", required=True, help="GitHub repository path, e.g. org/repo")
    parser.add_argument("--branch", required=True, help="Branch name used for Pages deployment")
    parser.add_argument("--domain", default="", help="Optional custom domain, e.g. www.example.com")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as strict issues for audit reports")
    parser.add_argument("--report", default="", help="Write plaintext report to file")
    parser.add_argument("--json", dest="json_output", default="", help="Write JSON report to file")
    return parser.parse_args()


def assign_state(code):
    if code == "pass":
        return "PASS"
    if code == "warning":
        return "WARNING"
    return "FAIL"


def check_settings(project, repo, branch, domain):
    results = []

    # Project and repository
    if project.strip():
        results.append(("Project name", "pass", "Project name is specified."))
    else:
        results.append(("Project name", "fail", "Project name is required and must be non-empty."))

    if repo.strip():
        results.append(("Repository path", "pass", "Repository path is specified."))
        if "/" not in repo.strip():
            results.append(("Repository path format", "warning", "Use org/repo format for Cloudflare Pages GitHub integration."))
    else:
        results.append(("Repository path", "fail", "Repository path is required and must be non-empty."))

    # Branch checks
    if not branch.strip():
        results.append(("Branch name", "fail", "Branch is required."))
    else:
        results.append(("Branch name", "pass", "Branch is set."))
        if len(branch.strip()) > 100:
            results.append(("Branch name length", "warning", "Branch name seems unusually long."))
        if branch.strip().startswith("/") or branch.strip().endswith("/"):
            results.append(("Branch name slashes", "fail", "Branch name should not start/end with '/'."))

        forbidden = ["..", " ", "\\"]
        if any(token in branch for token in forbidden):
            results.append(("Branch name characters", "fail", "Branch contains invalid characters or sequence."))

        normalized_branch = branch.strip().lower()
        if normalized_branch not in ["main", "master", "production", "deploy"]:
            results.append(("Branch convention", "warning", "Non-standard branch name; confirm Pages build config uses it."))
        else:
            results.append(("Branch convention", "pass", "Using a standard deployment branch names."))

    # Domain checks
    domain = domain.strip()
    if domain:
        lower = domain.lower()
        if lower.startswith("http://") or lower.startswith("https://"):
            results.append(("Domain format", "warning", "Omit protocol from custom domain (use example.com)."))
            lower = lower.split("://", 1)[1]
        if " " in lower:
            results.append(("Domain format", "fail", "Domain must not include spaces."))
        if lower.endswith("/"):
            results.append(("Domain format", "warning", "Trailing slash is unnecessary in domain entry."))

        if lower.startswith("www."):
            results.append(("Domain type", "warning", "Using www only; ensure apex redirect is configured."))
        else:
            results.append(("Domain type", "pass", "Apex domain detected; verify www redirect or CNAME as required."))

        results.append(("Domain whitespace normalized", "pass", f"Custom domain evaluated as '{lower}'."))
    else:
        results.append(("Custom domain", "warning", "No custom domain provided; using default *.pages.dev site."))

    # Recommended settings checkpoint
    results.append(("Build command configured", "warning", "Ensure Pages has a build command (e.g. npm run build, hugo, jekyll build)."))
    results.append(("Output directory configured", "warning", "Ensure Pages has an output directory (e.g. dist, build, public)."))

    results.append(("GitHub org migration check", "warning", "If repo moved orgs, re-auth Cloudflare GitHub app and check team permissions."))
    results.append(("Pages repository access", "warning", "Confirm Cloudflare Pages access to org/repo is active in the Connected Accounts settings."))

    return results


def build_report(project, repo, branch, domain, results, strict=False):
    report_lines = []
    report_lines.append("=== Cloudflare Pages Deployment Diagnostics ===")
    report_lines.append(f"Project : {project}")
    report_lines.append(f"Repository : {repo}")
    report_lines.append(f"Branch : {branch}")
    report_lines.append(f"Custom domain : {domain or '(not set)'}")
    report_lines.append("")

    summary = {"PASS": 0, "WARNING": 0, "FAIL": 0}
    checks = []

    for label, state, message in results:
        state_text = assign_state(state)
        icon = "✓" if state_text == "PASS" else "!" if state_text == "WARNING" else "x"
        report_lines.append(f"{icon} {state_text}: {label} - {message}")
        checks.append({"check": label, "status": state_text, "message": message})
        summary[state_text] += 1

    report_lines.append("")
    report_lines.append("--- Summary ---")
    report_lines.append(f"PASS: {summary['PASS']}  WARNING: {summary['WARNING']}  FAIL: {summary['FAIL']}")

    report_lines.append("")
    report_lines.append("--- Recommendations ---")

    recommendations = []
    if summary['FAIL']:
        recommendations.append("Resolve FAIL items before production deployment.")
        report_lines.append("1. Resolve FAIL items before production deployment.")
    else:
        report_lines.append("1. No FAIL items; still review warnings.")

    if strict and summary['WARNING']:
        recommendations.append("Resolve WARNING items under strict mode for audit consistency.")
        report_lines.append("2. Resolve WARNING items under strict mode for audit consistency.")
        rec_offset = 3
    else:
        rec_offset = 2

    principal_recs = [
        "Verify GitHub App permissions, organization SSO, and team access controls.",
        "Cross-check branch protections, required checks, and pipeline release workflow.",
        "Validate DNS records, SSL certificate state, and redirect behavior for root/www.",
    ]

    for idx, rec in enumerate(principal_recs, start=rec_offset):
        recommendations.append(rec)
        report_lines.append(f"{idx}. {rec}")

    report_lines.append("")
    report_lines.append("--- Operational Note ---")
    report_lines.append("This script does not call Cloudflare APIs. It is a local syntax and configuration review tool.")

    report_text = "\n".join(report_lines)
    report_json = {
        "project": project,
        "repository": repo,
        "branch": branch,
        "custom_domain": domain or None,
        "summary": summary,
        "checks": checks,
        "recommendations": recommendations,
        "note": "This script does not call Cloudflare APIs. It is local diagnostics only.",
    }

    return report_text, report_json


def render_report(report_text):
    print(report_text)


def write_report(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def write_json_report(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def main():
    args = parse_args()
    results = check_settings(args.project, args.repo, args.branch, args.domain)
    report_text, report_json = build_report(args.project, args.repo, args.branch, args.domain, results, strict=args.strict)
    render_report(report_text)

    if args.report:
        write_report(args.report, report_text)
        print(f"\nReport written to {args.report}")

    if args.json_output:
        write_json_report(args.json_output, report_json)
        print(f"JSON report written to {args.json_output}")


if __name__ == "__main__":
    main()

