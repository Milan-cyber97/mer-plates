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
