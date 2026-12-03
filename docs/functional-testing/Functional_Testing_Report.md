# MER PLATES - Independent Functional Testing Report

## Issue #29 - Independent Functional Testing

**Tester:** Erika Shrestha
**Testing date:** 1 December 2026
**Platform:** Windows desktop application
**Testing method:** Manual black-box functional testing

## 1. Objective

The purpose of this evaluation was to independently assess the functionality, reliability and user-facing behaviour of the MER PLATES restaurant reservation application. Positive and negative test scenarios were used to identify working features, defects and areas requiring improvement.

## 2. Test Results

| Test ID | Feature | Actual Result | Status |
|---|---|---|---|
| FT01 | Account registration | Awaiting additional verification | Pending |
| FT02 | Email verification | Awaiting technical lead verification | Pending |
| FT03 | Valid login | Existing user successfully logged in | Pass |
| FT04 | Invalid login | Invalid credentials were rejected | Pass |
| FT05 | Invalid email | Clear email validation message displayed | Pass |
| FT06 | Password recovery | No recovery option found on login screen | Feature gap |
| FT07 | Restaurant browsing | Home and restaurant listings loaded | Pass |
| FT08 | Search and filtering | Valid search, empty results and cuisine filtering worked | Pass |
| FT09 | Restaurant details and menu | Details loaded but menu functionality was reported as problematic | Partial pass |
| FT10 | Reservation creation | Reservation functionality was reported as problematic | Unresolved |
| FT11 | Booking history | Empty and populated booking histories displayed, but restaurant IDs appeared instead of names | Partial pass |
| FT12 | Reservation cancellation | No upcoming reservations available for testing | Blocked |
| FT13 | Profile update | Awaiting additional evidence | Pending |
| FT14 | Logout | Awaiting documented evidence | Pending |
| FT15 | Unauthenticated access | Awaiting additional evidence | Pending |

## 3. Identified Issues

- No visible password recovery option on the login screen.
- Restaurant menu functionality requires further investigation.
- Reservation creation requires further investigation.
- Booking history displays identifiers such as Restaurant #5 instead of descriptive restaurant names.
- The rating symbol appears incorrectly rendered on the restaurant details page.

## 4. Evidence

Fifteen screenshots were collected during independent functional testing. These are stored in the evidence directory and referenced in Evidence_Index.md.

## 5. Limitations

Registration and email verification require further confirmation from the technical lead. Reservation cancellation could not be evaluated because neither test account contained an upcoming reservation.

Additional evidence provided by Milan must be attributed separately. Reported defects remain unresolved until further investigation and retesting are completed.

## 6. Conclusion

The evaluation demonstrated that existing-user authentication, input validation, restaurant browsing, search and filtering operated successfully in the tested scenarios. However, limitations were identified in reservation functionality, menu access and booking information presentation.

Further investigation and regression testing are recommended before the application is considered fully functional.

## Follow-up Regression Testing - 3 December 2026

Additional independent functional testing was conducted to address previously incomplete scenarios.

| Test ID | Retest Result |
|---|---|
| FT01 | Registration workflow and subsequent successful login evidenced; account linkage requires confirmation |
| FT02 | Verification email received; redirect retest deferred |
| FT09 | Restaurant menu successfully displayed |
| FT10 | Reservation successfully created and displayed |
| FT11 | New reservation information displayed correctly |
| FT12 | Reservation successfully cancelled |
| FT13 | Profile name updated and retained during navigation |
| FT14 | Logout successfully returned the user to the sign-in screen |
| FT15 | Profile and bookings inaccessible after logout; Escape-key navigation requires further review |

### Updated Conclusion

The follow-up evaluation demonstrated improvements in restaurant menu access, reservation creation, cancellation and profile management.

Sixteen additional screenshots were collected to support the regression testing activities.

The earlier findings are retained for traceability. Successful retesting does not guarantee that previously identified defects have been permanently resolved.

Email verification redirect testing remains deferred. Escape-key navigation after logout requires further investigation, although access to profile and booking information was reported as restricted.

No application source code or database configuration was modified during this documentation update.
