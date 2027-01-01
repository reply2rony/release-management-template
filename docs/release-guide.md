# Release Management Guide (Sample / Demo)

A simple, starter guide to planning releases with the register in this repo.

## Release types
- **Normal** — planned, tested and approved through the usual route.
- **Emergency** — urgent fix; still record testing, approval and rollback.
- **Standard** — low-risk, pre-approved, repeatable change.

## Before the release window
1. Confirm the build/version being released is recorded.
2. Confirm testing has passed in a staging environment.
3. Confirm approval is recorded by the responsible role.
4. Write the rollback plan in plain, testable steps.
5. Notify affected users about the window and expected impact.

## During deployment
- Follow the deployment steps in order; note any deviation.
- Verify the service after each major step, not only at the end.
- If verification fails, use the rollback plan early rather than improvising.

## After deployment
- Record the outcome (Deployed / Rolled back / Partial).
- Link any incidents or follow-up fixes to the release record.
- Review what went well and update this guide for your team.

Sample / demo content only — adapt to your own change and release process.
