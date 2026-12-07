# JML Role-to-Entitlement Access Matrix

**Case study:** Nexa Financial Services (fictional)  
**Status:** Proposed baseline access profiles  
**Purpose:** Define the access expected for each job role to support least-privilege assessment.

## 1. Purpose

The access matrix translates job responsibilities into proposed system entitlements. It gives the JML control tester a baseline against which to compare requested and actual access.

Without an approved role-to-entitlement matrix, a tester may confirm that an access change matches a manager's request but still cannot conclude that the access is appropriate for the person's job.

This is a proposed design for the fictional case study. It is not a statement of Nexa's actual permissions.

## 2. Baseline role profiles

The detailed matrix is maintained in `role-entitlement-matrix.csv`.

| Role | SQL Server | BigQuery | Power BI |
|---|---|---|---|
| Data Analyst | Data_Analyst_Read | Analyst_Viewer | Analyst_Contributor |
| BI Analyst | BI_Analyst_Read | BI_Analyst_Viewer | BI_Analyst_Contributor |
| Senior Data Analyst | Senior_Data_Analyst_Read | Data_Analyst_Developer | Senior_Analyst_Contributor |
| Finance Reporting Analyst | Finance_Reporting_Read | None by default | Finance_Reporting_Viewer |
| Data Engineer | DataEngineer_ReadWrite | Data_Engineer_Editor | Data_Engineering_Viewer |

All listed workforce roles receive the standard Active_Employee identity profile in the fictional identity provider.

## 3. Least-privilege principles

1. **Default to the minimum access needed.** A person should not receive write, editor, contributor, or administrative permissions unless their responsibilities require them.
2. **Scope matters.** A role label such as Viewer or Contributor does not define which datasets, databases, reports, or workspaces the person can access. Those boundaries must also be configured and tested.
3. **Separate baseline and exceptional access.** Additional access requires a documented business reason, appropriate system-owner approval, and a defined review or expiry where suitable.
4. **Remove access on role change.** The new role's requirements replace the old role's baseline. A mover should not accumulate permissions across positions.
5. **No default access means no access.** Finance Reporting Analysts have no baseline BigQuery entitlement in this scenario. Any exception needs explicit justification and approval.

## 4. How to use the matrix during JML testing

For each joiner:
- Identify the person's role.
- Compare the requested systems and entitlements to the baseline.
- Investigate any unlisted or higher-level access.
- Confirm that required approvals exist before provisioning.

For each mover:
- Compare current access with the previous role's baseline.
- Compare proposed access with the new role's baseline.
- Confirm that obsolete entitlements are removed and new entitlements are approved.
- Investigate any retained access that is no longer justified.

For each leaver:
- Confirm that all in-scope workforce accounts and entitlements are disabled or revoked.
- Do not treat the role matrix as a substitute for the leaver population or system account inventory.

## 5. Illustrative assessment examples

### Example A: Finance Reporting Analyst with BigQuery access

The baseline profile assigns no BigQuery entitlement to a Finance Reporting Analyst. If such access appears, the tester should request the business justification and specific approval. The access is not automatically a failure if a properly approved exception exists, but it must not be treated as baseline access.

### Example B: Data Analyst with SQL write access

The baseline profile grants read-only SQL access. A write permission would exceed the baseline and require a clearly documented business need, system-owner approval, and assessment of the additional risk.

### Example C: Mover retaining old permissions

A BI Analyst moves into the Finance Reporting Analyst role. The mover process should remove BI entitlements that are no longer needed, including BigQuery viewer and Power BI contributor, and replace them with the finance role's baseline access. Retaining old permissions without justification creates access accumulation.

## 6. Important limitations

- The matrix uses fictional entitlement names and assumed system capabilities.
- It does not define detailed dataset, database, workspace, row-level, or column-level permissions.
- It does not include privileged access, emergency access, service accounts, application identities, or API keys.
- The Data Engineer and Senior Data Analyst profiles contain elevated permissions compared with read-only roles. They require stronger justification and more focused review.
- System owners must validate the proposed profiles before treating them as approved organisational standards.

## 7. Design decision for the next test iteration

Reassess the JML-003 and JML-004 mover events against these proposed profiles. This will help determine whether the resulting access matches the new role and whether old permissions were removed.

Until the matrix receives fictional system-owner approval within this case study, results based on it should be described as a comparison against a proposed baseline, not an approved access standard.
