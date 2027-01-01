# Release Management Template

A starter, sample-only template for release management: planning, testing, approving and deploying software or system changes in a controlled way, with a clear record of what was released, when, by whom, and how to roll back if something goes wrong.

![Sample / Demo diagram](docs/diagram.png)

## What is inside
- `release-management-template.csv` — sample release register with fictional example records.
- `docs/release-guide.md` — how to use the register and adapt it to your team.
- `scripts/release-summary.py` — starter learning template (Python) that reads the CSV and prints a summary by release type, status and environment.

## How to use
1. Copy the CSV and replace the sample records with your own planned releases.
2. Add a record as soon as a release is planned, before build or testing starts.
3. Fill in the testing and approval fields before the release window opens.
4. Write the rollback plan in plain steps before deployment, not during an incident.
5. After deployment, record the outcome and any follow-up fixes.

## Notes
Sample / demo content only. No real company data, no invented metrics, and no claim of production use. Scripts are starter learning templates — test before any real use.

## License
MIT — see LICENSE.
