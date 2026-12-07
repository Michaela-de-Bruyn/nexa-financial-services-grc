# JML Control: Objective and Scope

**Workstream:** Identity and Access Management  
**Control:** Joiner-Mover-Leaver (JML) access management  
**Case study:** Nexa Financial Services (fictional)  
**Status:** Initial design

## 1. Control objective

To ensure that workforce access to Nexa's in-scope technology systems is authorised, appropriate to each person's job responsibilities, changed when responsibilities change, and removed when access is no longer required.

The control is intended to reduce the risk of unauthorised access, excessive permissions, orphaned accounts, and inappropriate access to sensitive business or customer information.

## 2. Proposed control statement

When a person joins Nexa, changes role, or leaves the organisation, the relevant business manager must initiate and approve the access action. The responsible access administrator must provision, amend, or revoke the person's access to in-scope systems in line with the approved request and the person's effective employment or role-change date. The request, approval, implementation, and completion evidence must be retained. Exceptions must be recorded, assigned to an owner, and escalated where necessary.

This is a proposed control design for the fictional case study. Its operating requirements and timing thresholds will be defined and tested in later stages.

## 3. Scope

### In-scope identities

- Permanent employees who need access to the data environment.
- Contractors or temporary workers who receive access to the data environment.

### In-scope lifecycle events

| Event | Control expectation |
|---|---|
| Joiner | Access is approved and provisioned according to the person's role. |
| Mover | Existing access is reassessed; access no longer needed is removed and new access is approved before it is granted. |
| Leaver | Access is revoked in line with the person's effective termination date or time, including urgent termination cases. |

### In-scope systems

For this case study, the assumed data environment includes:

- A central identity directory or identity provider (platform not yet specified).
- Microsoft SQL Server.
- Google BigQuery.
- Microsoft Power BI.

These systems form the initial scope because they represent the assumed operational data source, cloud data warehouse, and reporting environment described in the repository overview.

### Out of scope for this first control

- Non-human identities such as service accounts, application identities, and API keys. These require a related but separate lifecycle and ownership process.
- Physical building access.
- A full review of every application used by the organisation.
- Penetration testing or technical vulnerability testing.

## 4. Roles involved

The detailed responsibility matrix will be developed in the next stage. The initial design assumes these roles:

- **HR or an authorised workforce administrator:** provides the authoritative joiner, mover, or leaver event and its effective date.
- **Line manager:** requests and approves access appropriate to the person's responsibilities.
- **System or data owner:** defines or validates which access roles are appropriate for their system or data.
- **Identity/access administrator:** implements approved provisioning, changes, and revocation.
- **Control owner:** oversees the process, monitors exceptions, and ensures that evidence is retained.

These are proposed roles, not confirmed details about a real organisation.

## 5. Key risks addressed

1. A new worker receives access without appropriate approval.
2. A worker retains access from a previous role after moving to a new position.
3. A leaver retains access after their employment ends.
4. Access granted in one system is missed when a worker changes role or leaves.
5. The organisation cannot demonstrate who approved or implemented an access change.

## 6. Assumptions and items to validate

The case study currently assumes that:

- HR or an authorised workforce administrator maintains reliable employment and role-change records.
- Managers understand the access needed for their team members.
- Each in-scope system has an identifiable owner and an administrator who can change access.
- Access requests and completion evidence can be recorded in a ticket or equivalent audit trail.

The following details remain unconfirmed and must not be presented as established facts:

- Which identity provider or access-management platform Nexa uses.
- Whether HR events flow automatically into an access-management process.
- The exact approval workflow and delegation rules.
- The required completion time for joiner, mover, and leaver actions.
- How the organisation handles urgent or after-hours termination notifications.

## 7. What good evidence should eventually show

For a sample JML event, the evidence should allow a reviewer to trace:

1. The workforce event and its effective date.
2. The access request and business justification.
3. The required approval.
4. The systems and roles affected.
5. Who implemented the access change and when.
6. Whether the result matched the approved request.
7. Any exception, its owner, and its resolution.

A missing document does not automatically prove that the control failed. The reviewer must distinguish between evidence that demonstrates a failure and evidence that is unavailable or insufficient to reach a conclusion.

## 8. Design status

This document establishes the control objective and initial scope only. It does not conclude that Nexa's control exists or operates effectively. The next stage will define responsibilities and the end-to-end process for joiners, movers, and leavers.
