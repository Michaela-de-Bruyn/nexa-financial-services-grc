# Nexa Financial Services: GRC Portfolio

A practical Governance, Risk and Compliance (GRC) portfolio exploring data governance, cybersecurity risk, identity and access management, AI governance, and continuous control assurance.

> **Project status:** In progress  
> **Case study:** Fictional South African financial services organisation  
> **Portfolio owner:** Michaela de Bruyn

## Purpose

This repository documents a hands-on GRC case study. It demonstrates how to define controls, identify and assess risks, evaluate evidence, document exceptions, and communicate assurance outcomes.

The work uses a fictional organisation and synthetic evidence. It does not represent an assessment, audit, or endorsement of any real company.

## Case study context

Nexa Financial Services is a fictional South African financial services organisation. For this portfolio, assume it operates a data environment that includes:

- SQL Server as an operational data source;
- Python-based extraction, transformation, and validation;
- Google BigQuery as a cloud data warehouse; and
- Power BI for business reporting.

Data practitioners may use developer AI tools such as Claude and Cursor during requirements analysis, SQL/Python development, debugging, testing, and documentation. These tools are treated as part of the development workflow, not as production data-pipeline components.

This architecture is a working scenario, not verified evidence. Assumptions will be labelled and revisited as the case study develops.

## Project approach

Each practical project follows **Build, Explain, Defend**:

1. **Build:** create the control design, assessment, test, or monitoring artefact.
2. **Explain:** document its purpose, owner, operation, evidence, and limitations.
3. **Defend:** justify decisions, challenge weak evidence, and explain exceptions and residual risk.

## Workstreams

- [Identity and Access Management: JML control project](identity-access-management/README.md)


[Start with the Identity and Access Management: JML control project](identity-access-management/README.md)


### 1. Identity lifecycle management: Joiners, Movers and Leavers

**First practical control project.**

Design and test a control that ensures user access is appropriately requested, approved, changed, reviewed, and removed when employment or role circumstances change.

Planned artefacts include:

- control objective, scope, owner, frequency, and control description;
- role and access matrix;
- synthetic employee and access records;
- access review and exception log;
- sample-based test procedure and results; and
- findings, recommendations, and remediation actions.

The project will distinguish control design from operating effectiveness. Any test results will apply only to the synthetic evidence created for this case study.

### 2. Third-party risk decision

Assess a fictional supplier using potentially conflicting evidence, such as a security questionnaire, independent assurance report, and contract terms. Document evidence gaps, risk implications, follow-up questions, and a defensible treatment or escalation decision.

### 3. Continuous control monitoring

Use synthetic records and SQL/Python to reconcile a defined population, identify access or control exceptions, and produce a repeatable monitoring result.

## Frameworks and reference points

The portfolio will use relevant parts of:

- ISO/IEC 27001:2022;
- ISO/IEC 27002 control guidance;
- NIST Cybersecurity Framework 2.0;
- NIST AI Risk Management Framework; and
- South Africa's Protection of Personal Information Act (POPIA).

Framework mappings are reference points for analysis. A mapping does not, by itself, demonstrate compliance or certification.

## Scope and limitations

This is a learning and portfolio project, not a formal audit, penetration test, legal opinion, certification assessment, or assessment of a real organisation. It will not use real customer information, employee records, credentials, or proprietary company material.

Risks described in the case study are hypotheses until supported by evidence. Where evidence is unavailable, the correct conclusion may be **unable to confirm**, rather than assuming that a control is absent.

## Repository structure

The repository will grow as each artefact is designed and explained. Initial work will focus on the identity lifecycle control rather than creating empty folders for every future workstream.

## How to read this portfolio

Start with the identity lifecycle control workstream as it is developed. Each artefact should make clear:

- what the control is intended to achieve;
- who is responsible for performing and reviewing it;
- how often it operates;
- what evidence demonstrates performance;
- how exceptions are handled; and
- what the test can and cannot conclude.

---

*This repository is an evolving portfolio. Content will be refined as the case study and supporting evidence are developed.*
