# Automated JML Control Testing

## Purpose

The Python script in this folder performs repeatable checks against the fictional JML evidence set. It uses the Python standard library only; no third-party packages are required.

## Run the checks

From the repository root:

```bash
python identity-access-management/tests/run_jml_checks.py
```

The script reads these files from `identity-access-management/synthetic-data/`:

- `workforce-events.csv`
- `access-requests.csv`
- `approval-records.csv`
- `implementation-logs.csv`
- `system-account-snapshot.csv`

It also reads `identity-access-management/role-entitlement-matrix.csv`.

By default, it writes `identity-access-management/jml-automated-findings.csv`. You can provide another output path:

```bash
python identity-access-management/tests/run_jml_checks.py --output ./jml-results.csv
```

## Checks performed

1. Required manager and system-owner approvals for provisioning requests.
2. Requests with no linked implementation log.
3. Implementation records without completed verification.
4. Provisioning before the requested effective date/time.
5. Standard leaver actions completed after the effective termination time.
6. Early standard-leaver disablement for policy review.
7. Urgent leaver actions completed more than 60 minutes after notification.
8. Urgent leaver notifications received after the effective termination time (review item; no notification SLA is assumed).
9. Active accounts associated with workers who have a leaver event.
10. Active accounts that do not match the supplied workforce event population.
11. Active entitlements that differ from the proposed role baseline.

## Reading the output

- `EXCEPTION` means the data meets a defined exception condition in this case-study script.
- `REVIEW` means the result needs human investigation or a policy decision before classifying it as a control failure.

The script identifies conditions in the supplied data. It does not independently prove that source extracts are complete, authentic, or reliable. It also does not determine legal compliance, business impact, or final risk severity.

## Important assumptions

- The one-hour urgent-leaver target and the standard-leaver timing rule come from the proposed case-study test plan.
- Every provisioning request is expected to have line-manager and system-owner approvals.
- The role-entitlement matrix is a proposed baseline and has not yet been formally approved within the fictional case study.
- A missing log is treated as missing evidence, not automatic proof that no action occurred.
- A last-login timestamp in an account snapshot is a lead for investigation; investigate it using underlying authentication and data-access records.

## Build, Explain, Defend

**Build:** run the script and inspect the generated CSV.

**Explain:** describe which input files are joined, which rules are applied, and why an output is an exception or review item.

**Defend:** explain the limits of the source data, challenge false positives, and show the evidence a control owner must provide before an exception can close.
