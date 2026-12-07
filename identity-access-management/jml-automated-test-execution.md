# JML Automated Test Execution: Initial Run

**Case study:** Nexa Financial Services (fictional)  
**Execution environment:** Windows PowerShell  
**Input:** Synthetic JML CSV evidence and proposed role-entitlement matrix  
**Status:** Initial local execution completed

## 1. Execution

The script was executed locally from the repository folder with:

```powershell
py identity-access-management\tests\run_jml_checks.py
```

The console confirmed:

```
JML control checks completed. Findings/reviews: 16
```

The script generated `identity-access-management/jml-automated-findings.csv` in the local working folder. After the user uploaded the generated file, the same execution output was added to this GitHub repository at [jml-automated-findings.csv](jml-automated-findings.csv).

## 2. Result summary

| Result | Count |
|---|---:|
| EXCEPTION | 9 |
| REVIEW | 7 |
| **Total** | **16** |

These are automated test outputs, not 16 separate incidents or necessarily 16 distinct root causes. Several checks can identify different attributes of the same underlying event.

## 3. Exceptions identified

| Automated ID | Event | System | Check | Interpretation |
|---|---|---|---|---|
| AUTO-001 | JML-002 | BigQuery | Implementation not verified | The implementation record does not evidence independent verification. |
| AUTO-002 | JML-002 | BigQuery | Missing required approval | The required system-owner approval is not recorded. |
| AUTO-003 | JML-002 | BigQuery | Approval incomplete before implementation | The access action lacks evidence that all required approvals were in place before implementation. This overlaps with AUTO-002. |
| AUTO-004 | JML-002 | BigQuery | Provisioned before effective date | Access was implemented five minutes before the employee's recorded start time. |
| AUTO-005 | JML-005 | BigQuery | Missing implementation log | No technical revocation log is linked to the BigQuery revocation request. |
| AUTO-006 | JML-005 | Identity Provider | Standard leaver action late | Disablement occurred one minute after the effective termination time. |
| AUTO-007 | JML-005 | SQL Server | Standard leaver action late | Revocation occurred eleven minutes after the effective termination time. |
| AUTO-014 | JML-007 | Power BI | Urgent revocation over target | Revocation occurred seventy minutes after notification, ten minutes beyond the proposed one-hour target. |
| AUTO-015 | Leaver reconciliation | BigQuery | Active account after leaver event | The account snapshot shows W-1005's BigQuery account still active after termination. |

## 4. Review items

| Automated ID | Event | System | Interpretation |
|---|---|---|---|
| AUTO-008 | JML-005 | Power BI | Access was disabled two minutes before the effective termination time. Confirm whether early disablement is permitted and authorised. |
| AUTO-009 | JML-006 | Identity Provider | Access was disabled ten minutes before the effective termination time. |
| AUTO-010 | JML-006 | SQL Server | Access was disabled eight minutes before the effective termination time. |
| AUTO-011 | JML-006 | BigQuery | Access was disabled seven minutes before the effective termination time. |
| AUTO-012 | JML-006 | Power BI | Access was disabled five minutes before the effective termination time. |
| AUTO-013 | JML-007 | HR notification | The urgent notification arrived ten minutes after the effective termination time. No separate HR notification SLA has yet been defined, so this is a review item rather than an automatic failure. |
| AUTO-016 | Unmatched account | SQL Server | W-1999 has an active account but no matching worker record in the supplied workforce event population. Identify the account owner and identity type before classifying it. |

## 5. Interpretation and control implications

### JML-002: separate symptoms, one underlying event

AUTO-001 through AUTO-004 all relate to the same BigQuery joiner request. They test different control attributes:
- verification;
- completeness of authorisation;
- approval before implementation; and
- activation no earlier than the employee's effective start time.

These should remain visible in the detailed test output. When writing a management finding, group them under one event-level issue rather than presenting them as four unrelated incidents.

### JML-005: leaver access not fully removed

The most significant issue is the active BigQuery account in the account snapshot. The missing implementation log alone is an evidence gap. The active account snapshot provides additional evidence that the account remained enabled at the snapshot date.

The recorded last-login timestamp should be investigated using underlying authentication and data-access logs. The snapshot alone does not prove what data the person accessed.

The late Identity Provider and SQL Server actions are separate timing exceptions. Power BI was disabled shortly before the effective time and therefore needs policy clarification.

### JML-007: two different process questions

The notification reached the access process ten minutes after the effective termination time. That raises a question about HR notification timeliness, but no notification SLA has been defined in this case study.

The Power BI revocation then took seventy minutes after notification. This exceeded the proposed one-hour response target by ten minutes.

### JML-006: policy ambiguity, not an assumed failure

All four accounts were disabled before the effective termination time. The automated script correctly classifies these as review items under the current case-study rules. The policy must define whether early disablement is permitted and what approval or handover safeguards apply.

## 6. Limitations of this run

- The script tested the supplied synthetic files, not a live identity platform.
- The automated checks identify conditions; they do not determine final risk severity or legal compliance.
- A review item requires human investigation before classification.
- Multiple automated outputs may relate to the same root cause.
- The role matrix remains a proposed baseline and requires fictional system-owner validation.
- The script execution was performed locally. Running Python does not automatically upload its output to GitHub; the generated CSV was subsequently uploaded and committed as a separate evidence file.

## 7. Reconciliation and close-out

The uploaded execution output was reconciled to the local console run: 16 rows, comprising 9 EXCEPTION outputs and 7 REVIEW outputs. Related outputs were grouped by underlying workforce event rather than treated as independent incidents.

- [Formal findings register](jml-formal-findings-register.csv) consolidates the automated outputs into three findings.
- [Automated-output crosswalk](jml-finding-crosswalk.csv) maps test outputs and exception IDs to findings or observations.
- [Management assurance report](management-assurance-report.md) presents the consolidated assessment and management action plan.
- [Remediation tracker](remediation-tracker.csv) records proposed owners, priorities, target-date placeholders, and closure evidence.
- [Remediation-to-finding crosswalk](jml-remediation-crosswalk.csv) maps each remediation action to the finding or observation it addresses.

The following remain open decisions and actions in the fictional case study:
1. Define the early-disablement rule for standard leavers.
2. Define a separate HR notification standard for urgent leavers.
3. Identify and classify W-1999.
4. Validate the proposed role-entitlement matrix and confirm system coverage.
5. Complete management actions and perform a retest.

## 8. Overall conclusion

The local script execution completed successfully and identified the deliberately designed exception and review scenarios. The output demonstrates repeatable testing over synthetic evidence. The initial simulated assessment is complete as a portfolio artefact; fictional remediation actions and retesting remain open.
