# JML Synthetic Evidence

This folder contains fictional, synthetic records for the Nexa Financial Services JML control case study. No real employee or customer information is used.

## Files

- `workforce-events.csv`: the authoritative fictional population of joiner, mover, and leaver events for the test period.
- `access-requests.csv`: system-level access requests or revocation instructions linked to each workforce event.
- `approval-records.csv`: recorded manager and system-owner decisions for provisioning and role changes.

## How the files relate

Use `event_id` to link the workforce event to its access requests. Use `request_id` to link each request to the approval records.

The workforce event listing is the starting population. The access requests describe what should happen. The approval records show which decisions have been documented. None of these files proves that a system administrator actually implemented the change. Implementation timestamps and resulting account states will be added separately.

## Deliberate evidence scenarios

- `REQ-007` has a line-manager approval but no system-owner approval record. The request is marked `PENDING_APPROVAL`. This is a designed approval gap, not proof that access was provisioned.
- Leaver actions rely on the authorised HR event as the revocation trigger. They do not require a manager to approve delaying or cancelling access removal.
- `JML-007` has an effective termination time of 09:00 and an HR notification time of 09:10 on 20 November 2026. The actual disablement times are not yet present, so revocation timeliness cannot yet be concluded.

## Data conventions

- All timestamps use South African Standard Time (SAST, UTC+02:00).
- Worker identifiers, approver identifiers, and references are fictional.
- Blank entitlement fields mean that no entitlement is requested after the action (for example, a revocation).
- `APPROVED` in a request state does not mean the access was implemented. It means the required approval records are present in this simulated request workflow.
- The case-study timing thresholds are proposed assumptions documented in the JML test plan, not legal requirements or universal industry standards.

## Important limitation

These files are synthetic evidence for a learning portfolio. They do not establish that a real organisation's controls exist, operate effectively, or comply with any framework.
