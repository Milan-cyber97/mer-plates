# MER PLATES — Risk and Change Management Register

**Review date:** 3 December 2026

## 1. Purpose

This register supplements the Agile Development Plan dated 27 November 2026. It records identified risks, implemented changes, mitigation measures and remaining limitations based on available project evidence.

It is a retrospective record and does not claim that a formal risk register was maintained throughout earlier development.

## 2. Risk Register

| ID | Risk | Priority | Mitigation and Evidence | Status |
|---|---|---|---|---|
| R01 | Email verification and new-account login failures | High | Independent authentication investigation and proposed changes in PR #42 | Open — live verification required |
| R02 | Duplicate or conflicting reservations | High | Availability checks and regression tests TC21 and TC22 | Partially mitigated — concurrency unverified |
| R03 | Unauthorised database access | High | Row Level Security evaluation and cross-user testing | Partially mitigated — permissions require further review |
| R04 | Integration conflicts | Medium | Separate branches, pull requests, peer review and CI | Mitigated through documented workflow |
| R05 | Invalid reservation information | Medium | Phone number validation and database migration | Mitigated within tested scenarios |
| R06 | Inconsistent navigation and accessibility | Medium | Independent usability evaluation and functional retesting | Partially mitigated |
| R07 | Assessment completion delays | High | GitHub task allocation, prioritisation and sprint planning | Ongoing |
| R08 | Unreviewed changes entering the main branch | Medium | Manual peer review policy following branch protection limitations | Partially mitigated |

## 3. Change Register

| ID | Change | Reason | GitHub Evidence |
|---|---|---|---|
| C01 | Profile upsert correction | Address duplicate key errors | a62688c |
| C02 | Reservation phone number validation | Improve input validation | efd6b3d |
| C03 | Database migration documentation | Support consistent backend configuration | c51db62 |
| C04 | Automated backend unit testing | Improve repeatable verification | fe3bb85 |
| C05 | GitHub Actions CI | Automate Python test execution | c9c3bf3 |
| C06 | Manual peer review policy | Address branch protection limitations | 47ac22d |
| C07 | Requirements and UML revisions | Improve accuracy and traceability | PR #41 |
| C08 | Authentication improvements | Address email validation and confirmation problems | PR #42 — proposed, not merged |
| C09 | Independent functional regression testing | Reassess previously identified defects | PR #48 |

## 4. Evaluation

The introduction of automated testing, continuous integration and peer review improved the repeatability and traceability of development activities.

However, automated mocked tests cannot establish complete live database reliability or security. Manual regression testing demonstrated successful behaviour within recorded scenarios, but concurrent reservations and comprehensive access control require further verification.

Formal project tracking was introduced during the later development stage. Earlier adoption of structured risk tracking, acceptance criteria and integration reviews would have improved coordination and reduced uncertainty.

## 5. Supporting Evidence

- [Agile Development Plan](SPRINT_PLAN.md)
- [Collaboration Policy](COLLABORATION_POLICY.md)
- [Manual Testing Report](../testing/TEST_REPORT.md)
- [Automated Unit Testing Report](../testing/UNIT_TEST_REPORT.md)
- [Defect Register](../../docs/testing-evidence/Defect_Register.md)
- [Security Evaluation](../../docs/security-evaluation/Security_Evaluation_Report.md)
- [GitHub Repository](https://github.com/Milan-cyber97/mer-plates)
