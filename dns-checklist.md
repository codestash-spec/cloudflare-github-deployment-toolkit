# Cloudflare Pages Custom Domain DNS Checklist

A practical operational checklist for Cloudflare Pages custom domain transitions.

## 1. Confirm domain topology

- Identify if you have a **www** subdomain and/or **apex** root domain.
- Cloudflare Pages typically requires CNAME for `www` and A/AAAA for apex (or CNAME flattening).
- Ensure the desired canonical domain is documented (e.g., `https://www.example.com`).

## 2. Zone configuration and record validation

- Validate DNS via `dig`/`nslookup` for configured records:
  - `www` -> CNAME to `<project>.pages.dev`
  - `@` -> A/AAAA per Cloudflare instructions
- Ensure no conflicting entries exist (e.g., both CNAME and A for same record).
- Ensure CAA policy allows Cloudflare cert authority (`letsencrypt.org` and `digicert.com`).

## 3. SSL/TLS status

- In Cloudflare dashboard, confirm custom domain shows `Active` and certificate issuance complete.
- Verify SSL mode: `Full` or `Full (strict)` for secure origin links.
- Confirm option `Always Use HTTPS` and `Automatic HTTPS Rewrites` are enabled.

## 4. Propagation and checks

- Validate DNS propagation from multiple resolvers:
  - `dig @1.1.1.1`, `@8.8.8.8`, `@9.9.9.9`
- Verify records are consistent globally, not stale from old host.
- Check TTL values and lower during deployment for rapid changes (e.g., 300s), increase later.

## 5. Redirect / canonicalization behavior

- Test root and www combos:
  - `curl -I https://www.example.com`
  - `curl -I https://example.com`
- Verify expected 301/308 routes and no 404s.
- Confirm trailing slash behavior and no redirect loops.

## 6. Cloudflare Pages-specific checks

- In Pages settings, verify custom domain has no pending errors.
- Confirm the domain appears on the Pages project and is verified.
- Check that both launch and marketed envs are using same routing/policy.

## 7. Escalation notes

- If the domain fails to validate, re-run DNS checks after 5-10 minutes.
- Check Cloudflare audit logs and edge errors for issue context.
- Document final DNS state in incident notes for the customer.

