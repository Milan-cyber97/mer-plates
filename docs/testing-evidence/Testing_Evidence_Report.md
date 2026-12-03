# MER PLATES - Independent Testing Evidence Report

**Author:** Erika Shrestha
**Issue:** #32
**Project:** MER PLATES Restaurant Reservation Application

## 1. Introduction

This report consolidates the independent testing evidence collected during the evaluation of MER PLATES. The evaluation focused on functional correctness, database security, usability and accessibility.

## 2. Testing Methodology

Manual black-box testing, database policy inspection and authorised test accounts were used to evaluate the application. Expected and observed outcomes were compared, and screenshots were collected to support the findings.

## 3. Evidence Summary

| Evaluation | Issue | Evidence Entries |
|---|---|---:|
| Functional Testing | #29 | 15 |
| Database Security | #30 | 25 |
| Usability and Accessibility | #31 | 9 |
| Total | | 49 |

Some screenshots were reused across evaluations. Therefore, the total represents evidence entries rather than unique tests.

## 4. Functional Testing Findings

Successful login, invalid credential handling, email validation, restaurant browsing, search and cuisine filtering were demonstrated.

Restaurant menu navigation and reservation functionality require further investigation. Booking history was displayed, although some restaurant names appeared as numerical identifiers rather than meaningful names.

## 5. Database Security Findings

Row Level Security was enabled on the reservations and profiles tables. Ownership-based policies were inspected, and cross-user read isolation was evaluated using authorised test accounts.

The observed reservation access results supported user-level data isolation. However, incomplete profile records limited the profile testing coverage.

Broad database privileges, including TRUNCATE permissions, were identified as requiring technical review. No destructive database operations were performed.

## 6. Usability and Accessibility Findings

The application provides restaurant discovery, navigation and understandable authentication error messages.

Areas requiring improvement include visible keyboard focus, rating icon consistency and meaningful restaurant names in booking history.

Visual accessibility observations do not constitute formal WCAG compliance certification.

## 7. Testing Limitations

Some registration, email verification, cancellation, profile update and other functional scenarios require additional evidence.

Database policy inspection does not establish that every permitted or restricted operation has been tested successfully.

The evaluation does not claim that all application defects have been resolved.

## 8. Professional Practice

Testing evidence was organised into dedicated documentation folders. Separate Git branches were used to maintain traceability and support collaborative review.

Existing screenshots were referenced rather than unnecessarily duplicated. Unresolved defects and incomplete tests were retained for further investigation.

## 9. Conclusion

The independent evaluation demonstrated several working application features while identifying areas requiring improvement in functionality, security and accessibility.

The consolidated evidence provides a structured record of the evaluation and supports future development, defect resolution and project review.

## 10. Supporting Evidence

- [Master Evidence Index](Master_Evidence_Index.md)
- [Functional Testing Evidence](../functional-testing/evidence/)
- [Database Security Evidence](../security-evaluation/evidence/)
- [Usability and Accessibility Evidence](../usability-evaluation/evidence/)
