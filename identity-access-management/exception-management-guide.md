# JML Exception Management and Remediation

**Case study:** Nexa Financial Services (fictional)  
**Status:** Initial simulated remediation plan

## Purpose

The exception log records issues identified during the JML test. The remediation tracker records the actions required to address those issues.

These are separate records:
- An **exception** describes what went wrong, the evidence, risk, owner, and required response.
- A **remediation action** describes the work needed to resolve the exception and the evidence required to close it.

An exception should not be marked closed merely because someone says it has been fixed. Closure requires evidence and an appropriate review.

## Files

- `exception-log.csv`: six initial exceptions from the simulated evidence.
- `remediation-tracker.csv`: nine proposed remediation actions linked to the exception IDs.

## How to manage an exception

1. Record the affected event, worker, system, and evidence references.
2. Describe the observed condition without assuming a cause that has not been investigated.
3. Identify the control criterion that was not met or could not be confirmed.
4. Assess severity using the organisation's risk methodology. Provisional ratings must be validated.
5. Assign an accountable owner and define the required action.
6. Set a target date through the appropriate governance process. Dates are currently marked TBD rather than invented.
7. Obtain evidence that demonstrates resolution.
8. Have an appropriate reviewer validate the closure evidence and update the status.

## Status definitions

- **OPEN:** the issue requires investigation or remediation.
- **IN PROGRESS:** an owner is actively working on the action.
- **PENDING VALIDATION:** the owner reports completion, but the reviewer has not confirmed the evidence.
- **CLOSED:** the required action is complete and closure evidence has been reviewed and accepted.
- **ACCEPTED RISK:** an authorised risk owner has formally accepted the residual risk, with rationale, scope, approval, and review date documented. This is not the same as fixing the issue.

## Important distinctions

- An unmatched account is not automatically an orphaned employee account. Identify its owner and identity type first.
- A recorded last-login time is an indicator for investigation; validate it against underlying authentication and data-access logs.
- A provisional severity rating is not final until impact, likelihood, data sensitivity, and exposure are assessed.
- Remediation completion does not automatically prove that the control is operating effectively. A retest may be required.
- Synthetic case-study exceptions do not represent actual company incidents.

## Next stage

Develop a role-to-entitlement access matrix. The matrix will provide a documented basis for testing whether access matches a person's job responsibilities and supports least-privilege decisions.
