# JML Control: RACI and Operating Workflow

**Workstream:** Identity and Access Management  
**Control:** Joiner-Mover-Leaver (JML) access management  
**Case study:** Nexa Financial Services (fictional)  
**Status:** Initial process design

## 1. Purpose

This document assigns responsibilities for the JML control and describes how access should move through the joiner, mover, and leaver processes.

The design separates:
- the authoritative workforce event;
- the business need for access;
- approval of system entitlements;
- technical implementation; and
- oversight, evidence retention, and exception management.

No single person should be able to request, approve, implement, and independently verify the same access change without an appropriate compensating review.

## 2. Roles

| Role | Responsibility in the process |
|---|---|
| HR / authorised workforce administrator | Maintains the authoritative workforce record and communicates joiner, mover, and leaver events with effective dates. |
| Line manager | Confirms the person's job responsibilities, requests access, and approves the business need. |
| System or data owner | Defines appropriate access roles for their system or data and approves system-level entitlements. |
| Identity and access administrator | Implements approved provisioning, modification, disabling, and revocation in the relevant systems. |
| JML control owner | Owns the control design and oversight, monitors exceptions and performance, and ensures control evidence is retained. |

These are proposed roles for the fictional case study. Nexa's actual reporting lines and job titles are not known.

## 3. RACI key

- **R – Responsible:** performs the activity.
- **A – Accountable:** owns the outcome and ensures the activity is completed.
- **C – Consulted:** provides input before the activity is completed.
- **I – Informed:** receives relevant updates.

Each activity has one accountable role in this proposed matrix. Some activities have more than one responsible role where work is shared.

## 4. RACI matrix

| Activity | HR / Workforce Admin | Line Manager | System / Data Owner | Identity & Access Admin | JML Control Owner |
|---|---:|---:|---:|---:|---:|
| Maintain workforce event and effective date | A/R | I | I | I | I |
| Submit joiner or mover access request | C | A/R | C | I | I |
| Confirm business need and job responsibilities | C | A/R | C | I | I |
| Approve system role and entitlement | I | C | A/R | I | I |
| Implement approved access change | I | I | C | R | A |
| Verify access matches the approved request | I | R | A | C | I |
| Communicate leaver event and effective date | A/R | I | I | I | I |
| Disable and revoke leaver access | I | I | C | R | A |
| Maintain transaction evidence and exception records | C | I | C | R | A |
| Monitor control performance and overdue exceptions | I | C | C | R | A |

**RACI design note:** The JML control owner is accountable for oversight of control execution, not for personally carrying out each access change. The identity and access administrator performs the technical work. The system or data owner approves the entitlement and provides independent validation where appropriate.

## 5. Joiner workflow

**Trigger:** A new employee or contractor is due to start and requires access.

1. HR records the approved workforce event, unique worker identifier, employment status, and effective start date.
2. The line manager submits an access request. It identifies the person's role, business justification, required systems, requested access level, and (for contractors) access end date.
3. The line manager confirms the business need. Each relevant system or data owner approves the requested system role and entitlement.
4. The identity and access administrator provisions the approved access. Access must not exceed the approved request. Privileged access requires the applicable additional approval.
5. The line manager or nominated reviewer confirms that the provisioned access matches the approved request.
6. The request, approvals, implementation record, and verification evidence are retained.

**Expected control behaviour:** No access is provisioned solely on an informal request or without the required approval. Any exceptional or urgent access route must be documented, time-bound, and subject to the organisation's approved exception process.

## 6. Mover workflow

**Trigger:** An employee or contractor changes role, team, responsibilities, or access requirements.

1. HR and/or the line manager records the role-change event and effective date through the defined process.
2. The line manager submits the access change request and identifies the access required for the new responsibilities.
3. The current access is compared with the proposed access. Access no longer needed is identified for removal; new or changed access is separately justified and approved.
4. The relevant system or data owner approves the new entitlements and checks for inappropriate combinations of access.
5. The identity and access administrator removes obsolete access and implements approved new access in line with the effective date.
6. The line manager or nominated reviewer verifies that the resulting access matches the approved role.
7. The request, before-and-after access information, approvals, implementation record, and verification evidence are retained.

**Expected control behaviour:** A mover should not accumulate permissions indefinitely by retaining access from previous roles. Removal and addition must both be addressed; approving new access alone is not sufficient.

## 7. Leaver workflow

**Trigger:** An employee or contractor's employment or engagement ends.

1. HR communicates the leaver event through the defined secure notification process, including the authoritative worker identifier and effective termination date/time.
2. The identity and access administrator disables the person's account and revokes access to the in-scope systems in accordance with the approved leaver procedure.
3. Where the departure is urgent or high risk, the designated urgent process must ensure that access is disabled as soon as the authorised notification is received. The exact service target and escalation path remain to be defined.
4. The relevant system or data owner or nominated reviewer confirms that the in-scope access has been removed, including any separately managed accounts within the scope.
5. The process owner reconciles the leaver population to account records to identify accounts that remain active or cannot be matched.
6. Any delay, failed revocation, or unmatched account is recorded as an exception, assigned to an owner, and escalated.
7. The workforce event, notification, disablement/revocation records, verification, reconciliation, and exception resolution evidence are retained.

**Expected control behaviour:** A leaver event must not be considered complete merely because the central directory account is disabled. In-scope application access must also be considered and verified.

## 8. Exception handling

Examples of exceptions include:

- an access request has no required approval;
- the workforce event is received late or contains conflicting information;
- access cannot be changed in one of the in-scope systems;
- a mover retains access from a previous role;
- a leaver account remains active or cannot be located;
- the administrator cannot produce implementation evidence; or
- the access record does not match the approved request.

For each exception, record:
- a unique reference;
- the affected worker identifier and system (using synthetic data in this portfolio);
- the event type and date;
- the issue and risk;
- the interim safeguard, if any;
- the accountable remediation owner;
- the target resolution date;
- escalation status; and
- closure evidence and reviewer.

An exception must remain open until the organisation verifies resolution or formally documents an authorised risk decision. A verbal assurance alone is not closure evidence.

## 9. Evidence expected by lifecycle event

| Event | Minimum evidence to retain |
|---|---|
| Joiner | Workforce event and start date; access request; business approval; system-owner approval; provisioned account/role record; implementation timestamp; verification. |
| Mover | Role-change event and effective date; current and proposed access; business and system-owner approvals; removal and addition records; implementation timestamps; verification. |
| Leaver | Leaver notification and effective date/time; account disablement and application revocation records; implementation timestamps; reconciliation result; exceptions and closure evidence. |

Evidence should be attributable to a person or system, dated, traceable to the request, and protected from unauthorised alteration.

## 10. Design decisions still open

The following must be defined before a control test can assess whether the process operated effectively:

1. **Time targets:** required completion windows for joiners, movers, standard leavers, and urgent leavers.
2. **Approval rules:** which access roles need manager approval, system-owner approval, or additional privileged-access approval.
3. **Notification channel:** how HR events reach the access administration function and how receipt is acknowledged.
4. **System inventory:** the authoritative list of in-scope applications and separately managed accounts.
5. **Reconciliation frequency:** how often workforce records are compared with active account populations.
6. **Evidence retention:** where evidence is stored, who can access it, and how long it is retained.

These decisions are intentionally left open rather than inventing service levels or claiming that a particular platform or process exists.

## 11. Design review questions

Before moving to test design, review the proposed process against these questions:

- Can access be granted before the required approvals are recorded?
- Can a manager approve access that they also administer without independent review?
- Does a mover process explicitly remove obsolete access?
- Does a leaver process cover every in-scope system, not just the identity directory?
- Can the organisation identify overdue or incomplete events?
- Can a reviewer trace each access change from the workforce event through to implementation and verification?

The next stage will turn these design requirements into testable control attributes and a synthetic evidence set.
