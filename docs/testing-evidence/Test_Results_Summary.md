# MER PLATES - Test Results Summary

**Author:** Erika Shrestha
**Issue:** #32

## 1. Functional Testing

| Test ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| FT01 | Account registration | Account created successfully | Additional evidence required | Pending |
| FT02 | Email verification | Account successfully verified | Additional evidence required | Pending |
| FT03 | Valid login | User successfully authenticated | Login successful | Pass |
| FT04 | Invalid login | Invalid credentials rejected | Error message displayed | Pass |
| FT05 | Invalid email | Invalid format rejected | Validation message displayed | Pass |
| FT06 | Password recovery | Recovery option available | No visible recovery option | Feature gap |
| FT07 | Restaurant browsing | Restaurant listings displayed | Listings displayed | Pass |
| FT08 | Search and filtering | Relevant results displayed | Search and filtering successful | Pass |
| FT09 | Restaurant details | Details and menu accessible | Details loaded; menu requires investigation | Partial |
| FT10 | Table reservation | Reservation successfully created | Functionality requires investigation | Unresolved |
| FT11 | Booking history | Correct booking information displayed | History displayed; restaurant identifier issue observed | Partial |
| FT12 | Cancellation | Eligible reservation cancelled | No upcoming reservation available for testing | Blocked |
| FT13 | Profile update | Updated information saved | Additional evidence required | Pending |
| FT14 | Logout | User session terminated | Additional evidence required | Pending |
| FT15 | Unauthorised access | Protected functionality restricted | Additional evidence required | Pending |

## 2. Database Security Evaluation

| Scenario | Observed Result | Status |
|---|---|---|
| Reservations RLS configuration | RLS enabled | Verified |
| Profiles RLS configuration | RLS enabled | Verified |
| Reservation ownership policies | Ownership conditions configured | Verified |
| Profile ownership policies | Ownership conditions configured | Verified |
| Own reservation access | Authorised records returned | Pass |
| Cross-user reservation access | Other users' records not returned | Pass |
| Own profile access | Existing owner profile returned | Pass |
| Cross-user profile access | Other users' profiles not returned | Pass within tested scope |
| Profile creation completeness | Missing profile records identified | Requires review |
| Database privileges | Broad privileges identified | Requires review |
| Runtime mutation security | Full insert, update and delete isolation not independently demonstrated | Incomplete |

## 3. Usability and Accessibility Evaluation

| Area | Observed Result | Status |
|---|---|---|
| Navigation | Main navigation accessible | Pass |
| Readability | Visual assessment performed | Qualitative |
| Interface consistency | Rating icon inconsistency identified | Requires improvement |
| Error feedback | Understandable validation messages displayed | Pass |
| Keyboard accessibility | Visible keyboard focus not observed | Fail for visible focus |
| Window responsiveness | Manual evaluation undertaken | Qualitative |
| Information clarity | Restaurant identifiers displayed instead of names | Requires improvement |
| Overall user experience | Core navigation available with identified limitations | Partial |

## 4. Evaluation Limitations

Pending tests are not counted as successful tests. Configuration verification is distinguished from runtime security testing.

The accessibility evaluation was manual and does not establish formal WCAG compliance.

The 49 screenshot entries include reused evidence and do not represent 49 unique tests.

## 5. Supporting Documentation

- [Master Evidence Index](Master_Evidence_Index.md)
- [Testing Evidence Report](Testing_Evidence_Report.md)
- [Defect Register](Defect_Register.md)


## 6. Final Regression Update

**Updated:** 5 December 2026

The original results above are retained as historical
testing evidence. Subsequent regression testing provides
additional verification of previously unresolved workflows.

### Functional Testing Reconciliation

| Test ID | Final Evidence | Updated Assessment |
|---|---|---|
| FT01 | AR05, AR08 | Registration passed subsequent testing |
| FT02 | AR06, AR07 | Email verification passed |
| FT03 | AR02, AR08 | Login passed |
| FT04 | Original functional testing | Pass retained |
| FT05 | AR03, AR04 | Invalid email rejection passed |
| FT06 | No subsequent verification | Password recovery feature gap; not an explicit SRS requirement |
| FT07 | AR09 | Restaurant browsing passed |
| FT08 | Original functional testing | Search and filtering passed |
| FT09 | AR10 | Menu display passed subsequent testing |
| FT10 | AR11, SEC-11 | Reservation creation passed |
| FT11 | AR15, SEC-09 | Reservations displayed; restaurant name issue not confirmed resolved |
| FT12 | AR16, AR17 | Cancellation and table release passed |
| FT13 | AR18 | Profile update passed |
| FT14 | AR19, SEC-03, SEC-04 | Local logout and session clearing passed |
| FT15 | SEC-12 | Protected screen access restriction passed |

These assessments supplement the original functional
testing results and do not retrospectively change them.

### Final Regression Results

| Test Category | Total | Passed | Failed | Inconclusive |
|---|---:|---:|---:|---:|
| Automated unit tests | 27 | 27 | 0 | 0 |
| Desktop regression | 23 | 23 | 0 | 0 |
| Android authentication | 8 | 8 | 0 | 0 |
| Android core functionality | 11 | 11 | 0 | 0 |
| Android security regression | 13 | 12 | 0 | 1 |

Final Android result: 31 of 32 checks passed (96.88%).

SEC-02 remained inconclusive because the background
request completed too quickly to observe the behaviour.
Related automated and desktop checks passed.

### Final Security Evaluation

- Row Level Security enabled across nine application tables.
- All 54 targeted unnecessary privilege combinations disabled.
- Cross-account booking form privacy defect corrected.
- Previous customer reservation and profile information cleared.
- Account switching and protected screen regression checks passed.
- Comprehensive API, RPC and database mutation isolation testing remains outstanding.

### Remaining Limitations

- Android testing was conducted on one physical device.
- Formal usability completion targets remain unverified.
- Performance benchmarking remains outstanding.
- Keyboard accessibility and measured text contrast require further evaluation.
- Simultaneous reservation concurrency requires further verification.
- Server-side session invalidation remains unverified.
- Complete peer review coverage has not been established.

### Final Supporting Evidence

- [Final Android Regression](../../evidence/testing/FINAL_ANDROID_REGRESSION.md)
- [Final Security Regression](../../evidence/testing/FINAL_SECURITY_REGRESSION.md)
- [Requirements Traceability Matrix](../uml/requirements-traceability-matrix.md)
- [Software Requirements Specification](../uml/requirements.md)
- [Security Hardening Migration](../../supabase/migrations/20261204_security_hardening.sql)

### Final Evaluation

MER PLATES demonstrates the core customer workflows
required for the academic prototype. The recorded testing
supports academic demonstration within the documented scope.

Historical defects, incomplete verification and accessibility
limitations are retained as evidence of critical evaluation
and opportunities for future development.

The application is not presented as a production-ready system.
