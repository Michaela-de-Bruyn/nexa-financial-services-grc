# JML Control: Testable Attributes and Test Plan

**Workstream:** Identity and Access Management  
**Control:** Joiner-Mover-Leaver (JML) access management  
**Case study:** Nexa Financial Services (fictional)  
**Status:** Proposed test design

## 1. Purpose

This document converts the JML control design into criteria that can be tested using evidence.

The test plan is designed for a simulated case study. It does not represent an audit of a real organisation or establish that Nexa's controls operate.

## 2. Control classification

The end-to-end JML process includes several control types:

| Control activity | Classification | Why |
|---|---|---|
| Approval before access is granted | Preventive | Helps stop unauthorised access before it occurs. |
| Role-based access approval | Preventive | Helps prevent excessive or inappropriate permissions. |
| Removal of obsolete access during a role change | Preventive / corrective | Prevents continued access that is no longer needed. |
| Disablement and revocation for leavers | Corrective | Removes access after an authorised leaver trigger. |
| Verification after implementation | Detective | Identifies differences between approved and actual access. |
| Workforce-to-account reconciliation | Detective | Helps identify missed events, unmatched accounts, and incomplete revocation. |

The process is event-driven for each JML event. The additional reconciliation is a proposed monthly detective activity.

## 3. Proposed control attributes

A reviewer should test whether the control demonstrates each of the following attributes.

| ID | Control attribute | What the evidence must demonstrate |
|---|---|---|
| JML-01 | Event completeness | Joiner, mover, and leaver events in the authoritative workforce listing are captured in the access process. |
| JML-02 | Authorisation | Required business and system-owner approvals exist before access is provisioned or increased. |
| JML-03 | Appropriate access | Actual access matches the approved role and business requirement. |
| JML-04 | Timely action | Provisioning, access changes, and revocation meet the approved case-study timing rules. |
| JML-05 | Complete system coverage | The action covers each in-scope system where the person has an account or entitlement. |
| JML-06 | Verification | A reviewer checks the implemented result against the approved request or leaver instruction. |
| JML-07 | Evidence and traceability | The event, request, approvals, implementation, timestamps, verification, and exceptions can be traced. |
| JML-08 | Exception handling | Failed, delayed, incomplete, or unmatched actions are recorded, assigned, escalated, and resolved or formally risk-accepted. |
| JML-09 | Reconciliation | The workforce population is compared with account populations to identify unmatched or inappropriate active accounts. |

## 4. Case-study timing assumptions

The organisation's actual service levels are unknown. To make this simulated test executable, the following timings are proposed as **case-study assumptions only**. They are not legal requirements or universal industry standards.

| Event | Proposed acceptance criterion |
|---|---|
| Joiner | Approved access is not enabled before the effective start date and is provisioned by the end of the start date where the request was approved in time. Late-approved requests are completed within one business day after approval, subject to the start-date restriction. |
| Mover | Obsolete access is removed by the effective role-change date. New access is enabled no earlier than the effective date and only after the required approvals. |
| Standard leaver | In this simulation, the workforce event's `effective_datetime` represents the end of the final working day and the access-removal deadline. In-scope access must be disabled or revoked at or before that timestamp. |
| Urgent leaver | In-scope access is disabled or revoked within one hour of receipt of an authorised urgent notification. |
| Workforce-to-account reconciliation | Performed monthly, with identified exceptions assigned and tracked to resolution. |

For the synthetic standard-leaver events, `effective_datetime` is deliberately treated as the access-removal deadline so that the test has an explicit, reproducible timestamp. This is a simplifying case-study assumption, not a universal HR or security rule. For the synthetic standard-leaver events, effective_datetime is deliberately treated as the access-removal deadline so the test has an explicit, reproducible timestamp. This is a simplifying case-study assumption, not a universal HR or security rule. The case study should later test whether these targets are sensible for the organisation's operating model and risk exposure. Any change must be documented rather than silently adjusted to make test results pass.

## 5. Test procedures

### Test A: Joiner events

1. Obtain the synthetic joiner event population for the review period.
2. Select the joiner records to test. For this portfolio, test the full synthetic population.
3. For each joiner, inspect the workforce event and effective start date.
4. Inspect the access request and confirm that it identifies the person, role, systems, requested entitlements, and business reason.
5. Confirm that the required manager and system-owner approvals are recorded before access is provisioned.
6. Compare the approved entitlements with the actual account and access records for each in-scope system.
7. Compare implementation timestamps with the proposed timing assumption.
8. Inspect evidence of post-provisioning verification.
9. Record any exception, evidence gap, or mismatch.

### Test B: Mover events

1. Obtain the synthetic mover event population for the review period.
2. For this portfolio, test the full synthetic population.
3. Inspect the role-change event and effective date.
4. Compare the person's access before and after the role change.
5. Confirm that the manager justified the new access and the relevant system owner approved it.
6. Confirm that access no longer required for the old role was removed.
7. Confirm that new access was not enabled before the effective date and required approvals.
8. Inspect implementation timestamps and verification evidence.
9. Record retained obsolete access, unauthorised access, delays, or evidence gaps as exceptions.

### Test C: Leaver events

1. Obtain the synthetic leaver event population for the review period, including any urgent leaver events.
2. For this portfolio, test the full synthetic population.
3. Inspect the authoritative notification and effective termination date/time.
4. Identify each in-scope system where the person held an account or entitlement.
5. Inspect the disablement or revocation record for each system.
6. Compare the implementation timestamp with the applicable case-study timing assumption.
7. Confirm that the result was verified and that any failed or delayed revocation was escalated.
8. Compare the leaver population with active account records to identify accounts that remain active.
9. Record exceptions and assess whether compensating safeguards were applied while remediation was pending.

### Test D: Monthly workforce-to-account reconciliation

1. Obtain the workforce listing and account exports for the same review date.
2. Confirm that the extracts cover the defined in-scope systems and have clear reporting dates.
3. Match worker identifiers to account identifiers using the documented matching logic.
4. Identify active accounts with no matching active workforce record.
5. Identify active workers who have no expected account, where an account should exist.
6. Investigate duplicates, unmatched identities, stale accounts, and inconsistent status values.
7. Inspect evidence that exceptions were assigned, escalated, and resolved.
8. Retain the input populations, reconciliation output, investigation notes, and reviewer sign-off.

## 6. Evidence requirements

| Evidence item | What it supports |
|---|---|
| Authoritative workforce event listing | Completeness and timing of joiner, mover, and leaver triggers. |
| Access request or ticket | Business justification, systems, requested entitlements, and event reference. |
| Approval record | Evidence of manager and system-owner authorisation. |
| Access role matrix | Basis for assessing whether access is appropriate to a role. |
| System account and entitlement exports | Actual access granted or retained in each in-scope system. |
| Administrator or platform audit logs | Who implemented the change and when. |
| Verification record | Evidence that the implemented result was checked. |
| Reconciliation output | Evidence of detective review across workforce and system account populations. |
| Exception log and closure evidence | Evidence that failures and mismatches were managed. |

Evidence should be dated, attributable, traceable to a specific event, and protected against unauthorised modification. Synthetic evidence will be used in this portfolio.

## 7. Recording test results

Each control attribute should receive one of the following outcomes:

- **Pass:** sufficient evidence demonstrates that the attribute was met.
- **Fail:** evidence demonstrates that the attribute was not met.
- **Unable to confirm:** evidence is missing, incomplete, contradictory, or insufficient to reach a conclusion.
- **Not applicable:** the attribute does not apply to the specific event, with a documented reason.

Do not record an item as a fail merely because evidence was not provided. Record the evidence gap and assess whether further investigation is possible. Equally, do not treat an unsupported verbal assurance as proof that the control operated.

## 8. Portfolio testing approach

The initial dataset will be synthetic and deliberately include both compliant and non-compliant scenarios. It will include examples such as:

- a joiner with complete approval and timely provisioning;
- a joiner whose access was provisioned without a required approval;
- a mover who retained an obsolete entitlement;
- a standard leaver whose access was removed late;
- an urgent leaver whose access was disabled within the assumed target;
- an account that remains active without a matching active workforce record; and
- an event with incomplete evidence where the correct result is unable to confirm.

Testing the full synthetic population allows every designed scenario to be evaluated. This is a learning choice, not a recommended sample size for every real-world audit. Real testing should consider population size, control frequency, risk, evidence reliability, and the audit objective.

## 9. Limitations

- The identity provider and exact system audit-log capabilities have not been selected.
- The timing targets are proposed case-study assumptions.
- The test cannot establish that the fictional organisation complies with ISO 27001, NIST, or POPIA.
- Synthetic results demonstrate the test method only; they do not provide assurance over a real environment.
- Service accounts, application identities, API keys, and other non-human identities remain outside this first JML test.

## 10. Next step

Create a small synthetic dataset that represents workforce events, access requests, approvals, and system account states. Use it to execute the tests, calculate exceptions, and produce a clear evidence-based result.
