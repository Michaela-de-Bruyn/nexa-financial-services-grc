# Identity and Access Management: JML Control Project

This folder contains the first practical control project in the Nexa Financial Services GRC portfolio. Nexa and all evidence are fictional; the records use synthetic identifiers and data.

## Project sequence

1. [Control objective and scope](jml-control-objective-and-scope.md)
2. [RACI and operating workflow](jml-raci-and-workflow.md)
3. [Control attributes and test plan](jml-control-attributes-and-test-plan.md)
4. [Proposed role-to-entitlement matrix](role-entitlement-matrix.md) and [CSV matrix](role-entitlement-matrix.csv)
5. [Synthetic evidence](synthetic-data/README.md)
6. [Initial test results and findings](jml-initial-test-results.md)
7. [Event-by-event test results](jml-event-test-results.csv)
8. [Role-access comparison](role-access-review.csv)
9. [Exception log](exception-log.csv), [remediation tracker](remediation-tracker.csv), and [exception management guide](exception-management-guide.md)
10. [Automated test script](tests/README.md)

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

## Next development stage

Run the Python test script and review its generated findings. Then document the matching logic and limitations, and refine the test results based on the output.
