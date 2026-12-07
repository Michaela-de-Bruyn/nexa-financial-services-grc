# Management Assurance Report: Identity Lifecycle Management (JML)

**Organisation:** Nexa Financial Services (fictional)  
**Portfolio:** Data Governance, Cybersecurity and AI Risk Assessment  
**Control area:** Identity and Access Management  
**Review period:** November 2026  
**Assessment status:** Initial simulated control assessment completed  
**Prepared by:** GRC portfolio analyst  
**Information classification:** Fictional case-study material; synthetic evidence only

## 1. Executive summary

This report presents the results of a simulated assessment of Nexa Financial Services' Joiner-Mover-Leaver (JML) access-management control. The assessment examined seven synthetic workforce events across the assumed Identity Provider, SQL Server, BigQuery, and Power BI environment.

The work included control design, a RACI and workflow, a proposed role-to-entitlement matrix, evidence review, manual testing, and an automated Python test run.

The automated script returned **16 outputs: 9 exceptions and 7 review items**. These outputs do not represent 16 separate incidents. After grouping related checks by underlying workforce event, the assessment identifies **three formal findings and three observations requiring management attention**.

**Overall simulated conclusion: the JML control did not operate effectively across all tested scenarios.** The most significant issue is the active BigQuery account belonging to a former worker. The assessment also identified a joiner access action without complete prior approval and before the start time, and an urgent Power BI revocation that exceeded the proposed response target.

This is a learning case study using deliberately constructed synthetic data. It is not an audit opinion, legal opinion, certification assessment, or assessment of a real organisation.

## 2. Objective and scope

### Objective

Assess whether the proposed JML process ensures that workforce access is:
- requested and approved by appropriate people;
- aligned to the worker's role and business need;
- provisioned, changed, and revoked at the defined effective time;
- independently verified; and
- supported by traceable evidence and exception management.

### Scope

The assessment covered:
- two joiner events;
- two mover events;
- three leaver events, including one urgent leaver;
- assumed access to an Identity Provider, SQL Server, BigQuery, and Power BI;
- access requests, approvals, implementation logs, and a 30 November 2026 account snapshot; and
- comparison against a proposed role-to-entitlement matrix.

Non-human identities, service accounts, API keys, physical access, and systems outside the four assumed platforms were excluded.

## 3. Methodology

The assessment followed these steps:

1. Defined the control objective, scope, roles, and operating workflow.
2. Established nine testable control attributes and case-study timing assumptions.
3. Created a synthetic workforce-event population and linked request, approval, implementation, and account-snapshot records.
4. Compared the evidence to the proposed role-entitlement baseline.
5. Performed manual event-level analysis.
6. Executed the Python test script locally in Windows PowerShell.
7. Reconciled the automated output and grouped related test exceptions into formal findings.

The script completed successfully and generated 16 rows in `jml-automated-findings.csv`. The output was committed to the GitHub project as execution evidence.

## 4. Results overview

### Event-level results

| Event | Type | Result | Key assessment |
|---|---|---|---|
| JML-001 | Joiner | Pass | Four in-scope access actions had approvals, implementation evidence, and verification. |
| JML-002 | Joiner | Fail | BigQuery access was provisioned five minutes before start, without system-owner approval, and without verification. |
| JML-003 | Mover | Pass against proposed baseline | Resulting entitlements matched the proposed Senior Data Analyst profile; matrix validation remains outstanding. |
| JML-004 | Mover | Pass against proposed baseline | Obsolete BigQuery access was removed and new SQL/Power BI entitlements matched the proposed Finance Reporting Analyst profile. |
| JML-005 | Leaver | Fail | Identity Provider and SQL Server revocation were late; BigQuery revocation has no implementation log and the account remained active. |
| JML-006 | Leaver | Review | Four accounts were disabled before the effective time; policy does not define whether early disablement is permitted. |
| JML-007 | Urgent leaver | Fail | Power BI revocation took 70 minutes after notification, 10 minutes beyond the proposed 60-minute target. |

The two mover results are limited to comparison with a proposed baseline. The role matrix is not yet approved by fictional system owners, and detailed dataset, database, and workspace boundaries have not been defined.

### Automated output summary

| Automated result | Count | Interpretation |
|---|---:|---|
| Exceptions | 9 | Conditions that met a defined exception rule in the synthetic dataset. |
| Review items | 7 | Items requiring human investigation or a policy decision. |
| **Total output rows** | **16** | Multiple rows can describe the same underlying event. |

The output-to-finding mapping is recorded in `jml-finding-crosswalk.csv`.

## 4.1 Provisional risk-rating rationale

The severity labels are qualitative and provisional. The fictional case study does not have an approved quantitative likelihood-impact methodology or a formal risk-appetite statement. These ratings are reasoned prioritisation judgements, not calculated residual-risk scores.

| Finding | Provisional rating | Rationale and uncertainty |
|---|---|---|
| JML-F01 | High | A former worker's BigQuery account remains active with an Editor entitlement, and the snapshot records a post-termination last-login timestamp. This warrants urgent containment and investigation. Actual data access, data sensitivity, and impact remain unverified. |
| JML-F02 | Moderate | One joiner BigQuery entitlement was enabled five minutes before the effective start time without the required system-owner approval or verification. The evidence does not show whether it was used during that period. |
| JML-F03 | Moderate | One Power BI revocation exceeded the proposed urgent response target by ten minutes. The other three system actions met the one-hour case-study target, and the account snapshot later showed all four accounts disabled. |

These ratings must be reassessed if additional evidence changes the view of exposure or impact. Residual risk is **not rated** because the simulated remediation actions have not been completed and retested. A management report should not imply that an open finding has been remediated or that residual risk has been accepted.

## 5. Formal findings

### JML-F01: Leaver access was not fully removed by the effective termination time

**Severity:** High (provisional)  
**Affected worker:** W-1005  
**Systems:** Identity Provider, SQL Server, BigQuery  
**Related automated outputs:** AUTO-005, AUTO-006, AUTO-007, AUTO-015  
**Related exceptions:** EXC-002 and EXC-006

**Condition**

The effective termination time was 17:00 on 14 November 2026. Identity Provider disablement occurred at 17:01 and SQL Server revocation at 17:11. No implementation log is linked to the BigQuery revocation request. The 30 November account snapshot shows the BigQuery account still active with the `Data_Engineer_Editor` entitlement. The snapshot also records a last-login timestamp of 19 November 2026.

**Criteria**

The case-study standard-leaver rule treats the workforce event's effective timestamp as the access-removal deadline. In-scope access should be disabled or revoked at or before that time, with implementation evidence and verification retained.

**Risk and potential impact**

A former worker may retain access to data and systems after the authorised relationship ends. The editor entitlement and recorded post-termination last-login timestamp increase the need for prompt investigation. The snapshot does not establish what data the worker accessed or whether any unauthorised activity occurred.

**Likely control weakness**

The process may not reliably trigger and verify revocation across separately administered systems. The precise root cause remains subject to investigation.

**Recommendation**

Contain the remaining BigQuery access, preserve relevant evidence, inspect authentication and data-access logs, investigate why BigQuery revocation was missed and why two other system actions were late, and introduce a cross-system completion check with independent verification.

**Closure evidence**

Account-disablement evidence, preserved logs, investigation and impact assessment, documented root cause, updated process or workflow, and a successful retest covering every in-scope system.

### JML-F02: Joiner access was provisioned before approval completion and the effective start time

**Severity:** Moderate (provisional)  
**Affected worker:** W-1002  
**System:** BigQuery  
**Related automated outputs:** AUTO-001, AUTO-002, AUTO-003, AUTO-004  
**Related exception:** EXC-001

**Condition**

BigQuery access was implemented at 08:55 on 10 November 2026, five minutes before the 09:00 start time. The request contains a line-manager approval but no system-owner approval. The request remains marked pending approval, and the implementation record is not verified.

The entitlement matches the proposed BI Analyst baseline. However, appropriate role fit does not replace mandatory authorisation, effective-date, or verification requirements.

**Criteria**

The case-study joiner rule requires manager and system-owner approval before provisioning, prohibits activation before the effective start time, and requires evidence that the resulting access matches the approved request.

**Risk and potential impact**

Access may be made available before the organisation has completed authorisation or before the worker is authorised to commence work. The synthetic evidence does not establish whether the user accessed BigQuery during the five-minute period.

**Likely control weakness**

The provisioning workflow may not enforce mandatory approval completion and effective-date conditions before activating access.

**Recommendation**

Introduce workflow gates that prevent activation until required approvals are present and the effective start time has arrived. Require post-provisioning verification and review whether access was used before the start time.

**Closure evidence**

Updated workflow or documented compensating control, approval records, access activity review, independent verification, and successful positive and negative test cases.

### JML-F03: Urgent leaver Power BI revocation exceeded the proposed response target

**Severity:** Moderate (provisional)  
**Affected worker:** W-1007  
**System:** Power BI  
**Related automated output:** AUTO-014  
**Related exception:** EXC-003

**Condition**

The urgent notification was received at 09:10 on 20 November 2026. The proposed case-study target required all in-scope access to be disabled or revoked within 60 minutes of receipt. Power BI revocation occurred at 10:20, 70 minutes after notification. This exceeded the proposed target by 10 minutes.

**Criteria**

The case-study urgent-leaver rule requires in-scope access to be disabled or revoked within one hour of an authorised urgent notification.

**Risk and potential impact**

A former worker may retain access to an application longer than the organisation's defined urgent-response target. The other three system actions met the proposed one-hour target.

**Likely control weakness**

The Power BI revocation path may be handled separately or may lack an effective overdue escalation. This is a hypothesis to investigate, not an established root cause.

**Recommendation**

Perform a root-cause review of the Power BI delay, define escalation when any in-scope system remains active, and test that urgent revocations complete within the approved target across all systems.

**Closure evidence**

Root-cause analysis, revised workflow or escalation rule, implementation evidence, and a successful urgent-leaver retest.

## 6. Observations requiring management attention

These items are not included as formal control findings because the evidence or criteria are not sufficient to classify them as failures.

### OBS-01: Unmatched active SQL Server account

The 30 November snapshot contains active SQL Server account W-1999, which does not match a worker in the supplied workforce-event population. Its identity type and owner are unknown. Management should identify the owner, sponsor, business purpose, identity type, and approval. Do not classify it as an orphaned employee account until that investigation is complete.

### OBS-02: Early leaver disablement policy is unclear

W-1005's Power BI access and all four W-1006 accounts were disabled before the recorded termination time. The current case-study rules do not define whether early removal is permitted or what approval, communication, and handover safeguards apply. Define the policy and record approved exceptions.

### OBS-03: Urgent-leaver notification arrived after the effective termination time

For W-1007, the notification was received 10 minutes after the effective termination time. The case study has no separate HR notification SLA. Treat this as a process review item until an approved notification requirement is defined and evidence is assessed against it.

## 7. Management action plan

| Priority | Management action | Proposed owner | Closure evidence |
|---|---|---|---|
| Critical | Disable W-1005's active BigQuery account and preserve relevant logs | BigQuery System Owner / IAM Administrator | Disablement log, preserved logs, independent confirmation |
| High | Investigate W-1005's post-termination login and assess any data access | Information Security / BigQuery System Owner | Investigation report and documented impact assessment |
| High | Correct W-1002's approval and pre-start provisioning workflow | IAM Process Owner / BigQuery System Owner | Updated workflow and successful retest |
| Medium | Resolve the W-1007 Power BI delay and implement an incomplete-revocation escalation | Power BI System Owner / IAM Process Owner | Root-cause analysis and retest evidence |
| High | Identify and validate W-1999 | SQL Server Owner / Identity Governance Owner | Identity classification, accountable owner, approved purpose, or revocation evidence |
| Medium | Define the early-disablement and urgent-notification rules | HR Process Owner / JML Control Owner | Approved policy and communication workflow |
| Medium | Validate the role-entitlement matrix and detailed access scope | System and Data Owners | Approved matrix with dataset, database, and workspace scope |
| High | Establish recurring workforce-to-account reconciliation | JML Control Owner / Identity Governance Owner | Dated reconciliation, exception log, independent review |

The remediation tracker records proposed owners and closure evidence. Target dates remain **TBD** and must be set by the fictional management team. No remediation is represented as completed.

## 8. Overall control conclusion

Based on the synthetic evidence and the proposed case-study criteria, the JML control is assessed as **not effective across all tested scenarios**.

The assessment identified three formal findings:
1. incomplete and late leaver access removal;
2. joiner access provisioned before approval completion and the effective start time; and
3. urgent Power BI revocation exceeding the proposed time target.

The assessment also identified three observations requiring further management decisions: an unmatched active account, unclear early-disablement rules, and delayed urgent-leaver notification without a defined notification SLA.

This conclusion is limited to the deliberately constructed synthetic population. The seven events do not support conclusions about the frequency of failures in a real organisation. The role matrix remains proposed, system coverage is based on an assumed four-system environment, and underlying authentication/data-access logs have not been independently inspected.

## 9. Limitations and assumptions

- Nexa Financial Services, its employees, systems, roles, and records are fictional.
- The evidence population contains seven workforce events and is designed for practical testing, not statistical sampling.
- Timing thresholds are case-study assumptions, not legal requirements or universal industry standards.
- The standard-leaver effective timestamp is treated as the revocation deadline for this simulation.
- The urgent-leaver one-hour target begins when the authorised notification is received.
- No authoritative application inventory or real identity-provider export has been provided.
- The role-entitlement matrix requires validation and approval within the case study.
- The assessment does not establish compliance with ISO/IEC 27001, NIST CSF, NIST AI RMF, or POPIA.

## 10. Evidence index

- [Control objective and scope](jml-control-objective-and-scope.md)
- [RACI and operating workflow](jml-raci-and-workflow.md)
- [Control attributes and test plan](jml-control-attributes-and-test-plan.md)
- [Synthetic evidence inventory](synthetic-data/README.md)
- [Proposed role-entitlement matrix](role-entitlement-matrix.md)
- [Role-access comparison](role-access-review.csv)
- [Manual event-level results](jml-event-test-results.csv)
- [Automated execution report](jml-automated-test-execution.md)
- [Raw automated findings](jml-automated-findings.csv)
- [Exception log](exception-log.csv)
- [Remediation tracker](remediation-tracker.csv)
- [Remediation-to-finding crosswalk](jml-remediation-crosswalk.csv)
- [Formal findings register](jml-formal-findings-register.csv)
- [Automated-output crosswalk](jml-finding-crosswalk.csv)

## 11. Portfolio close-out statement

This project demonstrates the design of an identity lifecycle control, the construction and assessment of synthetic evidence, manual and automated control testing, exception analysis, finding consolidation, risk-based recommendations, and management reporting.

The project demonstrates a practical GRC assurance method. It does not claim that a real company was audited or that the fictional control has been remediated.
