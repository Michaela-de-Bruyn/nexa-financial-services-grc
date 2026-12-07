# JML Synthetic Evidence

This folder contains fictional, synthetic records for the Nexa Financial Services JML control case study. No real employee or customer information is used.

## Files

- `workforce-events.csv`: starting population of joiner, mover, and leaver events.
- `access-requests.csv`: system-level access requests and revocation instructions linked to workforce events.
- `approval-records.csv`: manager and system-owner decisions for provisioning and role changes.
- `implementation-logs.csv`: system-level implementation timestamps and verification records.
- `system-account-snapshot.csv`: account status, entitlement, and recorded last-login timestamp as at 30 November 2026.

## How the files relate

Use `event_id` to link a workforce event to access requests. Use `request_id` to link a request to approval and implementation records. Use `worker_id` to compare the workforce population with the account snapshot.

The workforce event listing is the starting population. Requests describe what should happen; approvals show decisions; implementation logs record actions; the snapshot shows resulting account states at one point in time. No single file proves the entire control operated effectively.

## Deliberate evidence scenarios

- `REQ-007` has a line-manager approval but no system-owner approval. BigQuery access was nevertheless implemented before the worker's effective start time and is marked not verified.
- For leaver `JML-005`, the BigQuery revocation request has no implementation log, and the 30 November snapshot shows the account still active.
- For urgent leaver `JML-007`, Power BI revocation occurred 70 minutes after the urgent notification, exceeding the proposed one-hour case-study target.
- `JML-006` access was disabled shortly before the recorded termination time. The timing rule needs clarification on early disablement.
- The snapshot contains active SQL Server account `W-1999`, which does not match a worker in the supplied workforce event population. Its identity type and ownership are unknown.

## Data conventions

- All timestamps use South African Standard Time (SAST, UTC+02:00).
- For standard leaver events in this simulation, `effective_datetime` is treated as the access-removal deadline. For urgent leavers, the separate one-hour clock starts from `notification_datetime`.
- Worker identifiers, approver identifiers, account identifiers, and source references are fictional.
- Blank entitlement fields mean no entitlement is requested after the action, for example following revocation.
- `APPROVED` or an approval row does not prove implementation. Implementation logs and account-state evidence must also be examined.
- Case-study time targets are proposed assumptions documented in the JML test plan. They are not legal requirements or universal industry standards.

## Important limitation

These are synthetic evidence records for a learning portfolio. They do not establish that a real organisation's controls exist, operate effectively, or comply with any framework.
