# JML Initial Test Results and Exception Assessment

> **Workpaper status:** This file preserves the detailed event-level test analysis. The consolidated management report is the final management view for grouped findings, observations, provisional risk rationale and management actions. See the [Management Assurance Report](management-assurance-report.md), [Formal Findings Register](jml-formal-findings-register.csv) and [Automated-output Crosswalk](jml-finding-crosswalk.csv).

**Workstream:** Identity and Access Management  
**Control:** Joiner-Mover-Leaver (JML) access management  
**Case study:** Nexa Financial Services (fictional)  
**Test period:** November 2026  
**Status:** Initial simulated assessment

## 1. Executive assessment

The synthetic evidence set contains seven workforce events: two joiners, two movers, and three leavers. The associated request, approval, implementation, and account-state records were compared against the proposed JML control attributes and case-study timing assumptions.

**Overall simulated result: the control did not operate effectively across all tested scenarios.** The test identified access provisioned without complete approval and before a worker's start time, a former employee account that remained active, and an urgent revocation that exceeded the proposed time target. One additional account could not be matched to the supplied workforce population.

This conclusion applies only to the deliberately constructed synthetic dataset. It is not an audit opinion or a conclusion about any real organisation.

## 2. Evidence reviewed

| Evidence | Purpose |
|---|---|
| Workforce events | Starting population of joiners, movers, and leavers. |
| Access requests | Requested system actions, business reasons, effective dates, and workflow status. |
| Approval records | Evidence of manager and system-owner decisions. |
| Implementation logs | Evidence of technical action, timestamps, and post-action verification. |
| System account snapshot | Account status and entitlement at 30 November 2026, including recorded last-login timestamps. |
| Proposed role-entitlement matrix | Initial role baseline used to compare observed entitlements with job roles. |
| Role-access comparison | Event and account-level comparison of expected baseline and observed access. |

The files are linked using event IDs, request IDs, and worker IDs. Timestamps use SAST (UTC+02:00).

## 3. Results by workforce event

### JML-001: Joiner

**Result: Pass**

The four requested access actions (Identity Provider, SQL Server, BigQuery, and Power BI) have manager and system-owner approvals. Implementation occurred after the 3 November 2026 start time, and verification is recorded for each action. The observed entitlements match the proposed Data Analyst baseline.

### JML-002: Joiner

**Result: Fail**

BigQuery access was implemented at 08:55 on 10 November 2026, five minutes before the 09:00 start time. The request has a line-manager approval, but the required BigQuery system-owner approval is absent. The request remains marked pending approval, and the implementation log has no verification record.

The entitlement itself matches the proposed BI Analyst baseline. However, role fit does not cure an authorisation or timing failure. The evidence does not establish whether the employee used the access before their start time.

### JML-003: Mover

**Result: Pass against the proposed role baseline, subject to matrix validation**

SQL Server, BigQuery, and Power BI role changes were approved before the 5 November effective date and implemented on or after that date. The observed entitlements match the proposed Senior Data Analyst baseline, and verification is recorded.

The matrix remains a proposed portfolio baseline, not an approved organisational standard. The elevated BigQuery developer entitlement also requires validation of dataset scope and permitted actions.

### JML-004: Mover

**Result: Pass against the proposed role baseline, subject to matrix validation**

SQL Server and Power BI entitlements were changed, and BigQuery access was revoked on 12 November 2026. The resulting entitlements match the proposed Finance Reporting Analyst baseline, including no BigQuery account in the 30 November snapshot. The manager and relevant system-owner approvals are recorded, and implementation logs show verification.

The matrix remains a proposed portfolio baseline, not an approved organisational standard. Finance data scope and Power BI workspace boundaries still require definition.

### JML-005: Leaver

**Result: Fail**

The effective termination time was 17:00 on 14 November 2026.

- Identity Provider disablement occurred at 17:01, one minute after the effective time.
- SQL Server revocation occurred at 17:11, eleven minutes after the effective time.
- Power BI revocation occurred at 16:58, two minutes before the effective time.
- No BigQuery implementation log exists for request REQ-017.
- The 30 November account snapshot shows the worker's BigQuery account still active with the Data_Engineer_Editor entitlement.

The active BigQuery account is a confirmed exception within this synthetic evidence set. The snapshot records a last-login timestamp of 19 November 2026. This is an important indicator requiring investigation against the underlying authentication logs; the snapshot alone should not be treated as a complete investigation of post-termination activity.

The failure to produce a BigQuery revocation record, combined with the active account snapshot, indicates that access was not fully removed in the scenario.

### JML-006: Leaver

**Result: Review required; not rated as a failure against the current timing threshold**

All four in-scope accounts were disabled between 16:50 and 16:55 on 18 November 2026. The recorded effective termination time was 17:00.

The current standard-leaver criterion says access must be removed no later than the end of the person's final working day. It does not explicitly state whether access may be removed before the effective termination time. The process design says actions should align with the effective date/time, so this requires clarification.

Do not silently treat early disablement as either acceptable or a failure. The case study should define whether early removal requires documented approval and how handover arrangements are handled.

### JML-007: Urgent leaver

**Result: Fail**

The urgent notification was received at 09:10 on 20 November 2026. Under the proposed one-hour target, all in-scope access should have been removed by 10:10.

| System | Disablement / revocation | Time from notification | Result |
|---|---:|---:|---|
| Identity Provider | 09:18 | 8 minutes | Pass |
| SQL Server | 09:25 | 15 minutes | Pass |
| BigQuery | 09:50 | 40 minutes | Pass |
| Power BI | 10:20 | 70 minutes | Fail |

Power BI access exceeded the proposed target by ten minutes. The 30 November snapshot shows all four accounts disabled. The timing exception remains relevant even though access was later removed.

## 4. Account reconciliation result

The 30 November 2026 account snapshot was compared with the supplied workforce-event population.

| Worker | Workforce status based on supplied events | Snapshot observation | Assessment |
|---|---|---|---|
| W-1001 | Active in case study | Four active accounts | Matches proposed role baseline. |
| W-1002 | Active in case study | Four active accounts | Role fit matches, but BigQuery authorisation and timing exception remains. |
| W-1003 | Active in case study | Four active accounts | Matches proposed role baseline. |
| W-1004 | Active in case study | Three active accounts; no BigQuery account row | Consistent with the recorded BigQuery revocation and proposed role baseline. |
| W-1005 | Leaver effective 14 November | BigQuery account remains active | Confirmed residual-access exception in the supplied snapshot. |
| W-1006 | Leaver effective 18 November | Four accounts disabled | No active account shown; early-disablement timing needs clarification. |
| W-1007 | Leaver effective 20 November | Four accounts disabled | No active account shown; Power BI revocation was late against urgent target. |
| W-1999 | No matching workforce event supplied | Active SQL Server account | Unmatched identity; nature and ownership require investigation. |

The W-1999 account must not automatically be labelled an orphaned employee account. It could be a contractor or a non-human identity, or it could be stale. The owner, business purpose, identity type, sponsor, and authorisation must be established before classifying it.

This comparison is an analyst-performed simulation. It does not prove that Nexa's proposed monthly reconciliation control was actually performed by a control owner.

## 5. Results against the control attributes

| Attribute | Initial result | Rationale |
|---|---|---|
| JML-01 Event completeness | Unable to confirm | The supplied event file is the test population, but no source extraction or HR-to-event completeness evidence is available. |
| JML-02 Authorisation | Fail | JML-002 BigQuery access was provisioned without the required system-owner approval. |
| JML-03 Appropriate access | Partially assessed / unable to confirm overall | Observed entitlements for W-1001 to W-1004 match the proposed baseline. The matrix is not approved, detailed dataset/workspace scope is undefined, and W-1999 remains unidentified. |
| JML-04 Timely action | Fail | JML-002 was provisioned before its start time; JML-005 actions were late; JML-007 Power BI exceeded the urgent target. |
| JML-05 Complete system coverage | Unable to confirm | The scenario includes four assumed systems, but no authoritative application inventory proves this is the complete scope. |
| JML-06 Verification | Fail | JML-002 BigQuery implementation is marked not verified. |
| JML-07 Evidence and traceability | Fail | The JML-005 BigQuery revocation request has no implementation log, and the account remains active in the snapshot. |
| JML-08 Exception handling | Unable to confirm | No evidence of an operating formal exception process, escalation, or independent closure review was supplied. A simulated exception log has now been created as a portfolio artefact. |
| JML-09 Reconciliation | Unable to confirm | The analyst's comparison found residual and unmatched accounts, but no evidence shows a recurring reconciliation was performed by the control owner. |

## 6. Initial findings

### Finding JML-F01: Access remained active after a worker's termination

**Severity:** High (provisional)  
**Affected worker:** W-1005  
**System:** BigQuery  
**Evidence:** HR-EVT-005, REQ-017, SNAP-018

**Condition:** The worker's employment ended on 14 November 2026 at 17:00. The 30 November snapshot still shows an active BigQuery account with the Data_Engineer_Editor entitlement. No implementation log demonstrates that the revocation was completed.

**Risk:** A former worker may retain access to business or customer data after their authorised relationship with the organisation has ended. The actual impact depends on the data classification, permission scope, and any activity performed after termination.

**Likely control weakness:** The leaver process did not result in verified revocation across every in-scope system, and the account reconciliation did not prevent or promptly identify the residual access in the scenario.

**Recommendation:** Disable the account immediately in the scenario, preserve relevant logs, investigate the recorded post-termination last-login timestamp, determine whether data was accessed, identify the process failure, and require evidence-backed verification for every in-scope application.

**Rating note:** High is provisional because the scenario places the account in a data warehouse and shows an active editor entitlement. A real assessment would validate data sensitivity, actual permissions, exposure, and activity before finalising severity.

### Finding JML-F02: Access was provisioned before required approval and start date

**Severity:** Moderate (provisional)  
**Affected worker:** W-1002  
**System:** BigQuery  
**Evidence:** HR-EVT-002, REQ-007, APR-013, LOG-007

**Condition:** BigQuery access was provisioned at 08:55 on 10 November, before the 09:00 start time. The system-owner approval is missing, the request remains pending approval, and the implementation is not verified.

**Risk:** A user may receive access before the organisation has completed the required authorisation and before the approved access date.

**Recommendation:** Require the provisioning workflow to block activation until all mandatory approvals and the effective start date are satisfied. Review any exceptions and retain independent verification evidence.

### Finding JML-F03: Urgent leaver revocation exceeded the proposed time target

**Severity:** Moderate (provisional)  
**Affected worker:** W-1007  
**System:** Power BI  
**Evidence:** HR-EVT-007, REQ-026, LOG-025

**Condition:** Power BI revocation occurred at 10:20, seventy minutes after the 09:10 urgent notification. The proposed control target is one hour.

**Risk:** A former worker may retain application access longer than the organisation's approved urgent-leaver response target.

**Recommendation:** Investigate why Power BI revocation lagged behind the other systems, determine whether the delay was due to manual processing or a separate administration queue, and define an escalation or automated confirmation mechanism for incomplete revocations.

## 7. Additional observations

**Unmatched SQL Server account:** W-1999 has an active SQL Server account but no matching worker event in the supplied population. Establish identity type and ownership before classifying it as an orphaned account. If it is a workforce identity, determine why the corresponding HR event is absent. If it is non-human, assess it under a separate service-account lifecycle control.

**Early leaver disablement:** W-1006's accounts were disabled five to ten minutes before the recorded termination time. Clarify whether this was authorised and refine the control timing rule so it addresses both premature and late disablement.

**Role appropriateness:** A proposed role-entitlement matrix and role-access comparison have now been added. Observed entitlements for W-1001 to W-1004 match the proposed baseline. The matrix still requires system-owner validation, and detailed dataset, database, and workspace scopes remain undefined. The comparison does not remove the separate JML-002 authorisation failure.

## 8. Remediation priorities

| Priority | Action | Suggested owner | Closure evidence |
|---|---|---|---|
| 1 | Disable and investigate W-1005's active BigQuery account | BigQuery system owner / IAM administrator | Disablement log, investigation record, reviewer sign-off |
| 2 | Correct the JML-002 approval and pre-start provisioning workflow | IAM process owner / BigQuery system owner | Updated workflow rule and successful retest |
| 3 | Resolve the delayed JML-007 Power BI revocation | Power BI system owner | Root-cause record and evidence of retest |
| 4 | Identify and validate W-1999 | SQL Server owner / identity governance owner | Account owner, identity type, business justification, approval or removal evidence |
| 5 | Clarify and document early-disablement rules | HR process owner / JML control owner | Approved timing standard and exception process |
| 6 | Validate and approve the proposed role-to-entitlement matrix | System and data owners | Approved role matrix and periodic review record |
| 7 | Formalise the monthly workforce-to-account reconciliation | JML control owner | Dated reconciliation, exception log, review and closure evidence |

## 9. Limitations and next steps

- The evidence is synthetic and deliberately includes exceptions.
- No actual identity provider, ticketing platform, or source audit-log export has been inspected.
- The 30 November account snapshot is a point-in-time extract, not a complete history of account activity.
- The case-study timing thresholds are assumptions, not legal requirements or universal industry standards.
- No authoritative role-access matrix, complete application inventory, or real control-owner review evidence has been provided.

The event-level analysis is retained as supporting working paper. The final grouped findings and management conclusions are recorded in the [Management Assurance Report](management-assurance-report.md).
