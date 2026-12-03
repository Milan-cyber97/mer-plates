# MER PLATES - Defect Register

**Author:** Erika Shrestha
**Issue:** #32 - Independent Testing Evidence

## 1. Purpose

This register documents defects, security concerns and usability limitations identified during independent evaluation.

Severity levels are provisional recommendations based on potential impact.

## 2. Identified Issues

| ID | Description | Severity | Status |
|---|---|---|---|
| DEF-01 | Restaurant menu navigation reported as unreliable | Medium | Requires investigation |
| DEF-02 | Table reservation functionality reported as unreliable | High | Requires investigation |
| DEF-03 | Booking history displays restaurant identifiers instead of names | Medium | Open |
| DEF-04 | Missing or inconsistent rating icon | Low | Open |
| DEF-05 | No visible keyboard focus during navigation testing | Medium | Open |
| DEF-06 | No visible password recovery option | Medium | Requires review |
| DEF-07 | Missing profile records for some registered users | High | Requires investigation |
| DEF-08 | Broad database privileges including TRUNCATE | High | Requires security review |

## 3. Recommended Improvements

- Investigate restaurant menu navigation.
- Verify the complete reservation workflow.
- Display meaningful restaurant names in booking history.
- Correct inconsistent rating icons.
- Provide visible keyboard focus indicators.
- Review password recovery functionality.
- Investigate missing user profile records.
- Review database privileges using the principle of least privilege.

## 4. Evidence Traceability

- DEF-03: Functional testing evidence FT11_03.
- DEF-04: Usability evaluation evidence UA03_01.
- DEF-05: Manual keyboard navigation observation.
- DEF-07: Security evaluation evidence 23 and 24.
- DEF-08: Security evaluation evidence 09 and 12.

DEF-01 and DEF-02 require further reproducible testing.

## 5. Limitations

This register records findings and recommendations rather than completed fixes. Unresolved issues should remain open until corrective changes are implemented and independently verified.

## 6. Supporting Documentation

- [Master Evidence Index](Master_Evidence_Index.md)
- [Testing Evidence Report](Testing_Evidence_Report.md)
