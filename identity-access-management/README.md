# Identity and Access Management: JML Control Project

This folder contains the first practical control project in the Nexa Financial Services GRC portfolio. Nexa and all evidence are fictional; the records use synthetic identifiers and data.

## Project deliverables

### Control design
1. [Control objective and scope](jml-control-objective-and-scope.md)
2. [RACI and operating workflow](jml-raci-and-workflow.md)
3. [Control attributes and test plan](jml-control-attributes-and-test-plan.md)
4. [Proposed role-to-entitlement matrix](role-entitlement-matrix.md) and [CSV matrix](role-entitlement-matrix.csv)

### Evidence and testing
5. [Synthetic evidence inventory](synthetic-data/README.md)
6. [Event-by-event manual test results](jml-event-test-results.csv)
7. [Role-access comparison](role-access-review.csv)
8. [Python test instructions](tests/README.md) and [test script](tests/run_jml_checks.py)
9. [Automated execution report](jml-automated-test-execution.md)
10. [Raw automated findings CSV](jml-automated-findings.csv)

### Assurance and management reporting
11. [Initial detailed test workpaper](jml-initial-test-results.md)
12. [Formal findings register](jml-formal-findings-register.csv)
13. [Automated-output crosswalk](jml-finding-crosswalk.csv)
14. [Exception log](exception-log.csv) and [exception management guide](exception-management-guide.md)
15. [Remediation tracker](remediation-tracker.csv)
16. [Remediation-to-finding crosswalk](jml-remediation-crosswalk.csv)
17. [Management assurance report](management-assurance-report.md)

## Current simulated outcome

The initial scenario identified:
- BigQuery access provisioned before the effective start time and without required system-owner approval;
- a BigQuery account that remained active after a worker's termination;
- Power BI revocation exceeding the proposed urgent-leaver target;
- a SQL Server account that could not be matched to the supplied workforce population; and
- an early-disablement policy question for a standard leaver.

These are simulated test results, not findings about a real organisation.

## Important control-testing distinctions

- A request is not evidence that access was implemented.
- An approval is not evidence that implementation was verified.
- A missing implementation log is an evidence gap; compare it with actual account state and other reliable records before concluding that no action occurred.
- An unmatched account must be identified and classified before calling it an orphaned employee account.
- A role-to-entitlement matrix must be validated by system and data owners before it becomes an approved baseline.
- Automated `REVIEW` outputs need human assessment; the script does not make final risk decisions.

## Project status and close-out

The initial JML control design, synthetic evidence set, manual test results, local Python execution, automated findings, formal finding consolidation, remediation mapping, and management assurance report are complete.

The assessment remains a simulated portfolio exercise. Management actions are still open in the scenario; no remediation or retest is claimed as completed. The role matrix requires owner validation, the W-1999 account needs identity classification, and the early-disablement and urgent notification standards need explicit policy decisions.

**Portfolio phase:** Project 1 built and initially assessed. The next workstream is the third-party risk decision. Management remediation and retesting remain future steps within the fictional scenario.
