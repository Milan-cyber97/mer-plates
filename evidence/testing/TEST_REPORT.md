# MER PLATES — Software Testing Report

## 1. Project Information

- Module: CMS22202 Software Engineering
- Project: MER PLATES
- Application: Android restaurant reservation system
- Frontend: Python and Kivy
- Backend: Supabase and PostgreSQL
- Test device: Redmi 12
- Build environment: Ubuntu WSL and Buildozer
- Testing approach: Manual functional and integration testing

## 2. Testing Objectives

The objectives were to evaluate application functionality,
input validation, authentication, reservation management,
profile management and database integration.

## 3. Functional Test Results

| ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Create reservation | Booking appears in reservations | Booking displayed successfully | PASS |
| TC02 | Cancel reservation | Reservation is cancelled | Cancellation successful | PASS |
| TC03 | Register and verify email | Account registered and verified | Email confirmed in Supabase; redirect issue observed | PASS WITH ISSUE |
| TC04 | Login with existing account | User accesses application | Login successful | PASS |
| TC05 | Edit profile repeatedly | Profile changes saved | Repeated updates successful after fix | PASS |
| TC06 | Change password | New password accepted | Login with new password successful | PASS |
| TC07 | Logout | User session ends | Logout successful | PASS |
| TC08 | Incorrect password | Login rejected | Invalid credentials message displayed | PASS |
| TC09 | Empty login fields | Validation message displayed | Email and password required message displayed | PASS |
| TC10 | Invalid email format | Invalid email rejected with suitable feedback | Rejected with generic credentials message | PARTIAL PASS |
| TC11 | Password masking | Password characters hidden | Password masked | PASS |
| TC12 | Missing customer name | Booking rejected | Name required message displayed | PASS |
| TC13 | Empty phone number | Booking rejected | Phone number required message displayed | PASS |
| TC14 | Phone number too short | Booking rejected | Invalid phone number rejected | PASS |
| TC15 | Letters in phone number | Booking rejected | Invalid phone number rejected | PASS |
| TC16 | Valid phone number | Reservation created successfully | Booking successful | PASS |
| TC17 | Database phone storage | Contact number stored | Non-empty phone value confirmed in Supabase | PASS |

## 4. Test Summary

- Total recorded checks: 17
- Full passes: 15
- Pass with known issue: 1
- Partial passes: 1

These results describe the recorded manual tests only.
They do not represent complete system or security coverage.

## 5. Defects Identified and Resolved

### DEF01 — Profile update permission error

Problem:
Profile information could not be synchronised with the
Supabase profiles table because of insufficient permissions.

Resolution:
Authenticated users were granted the required table
permissions, with existing row-level security policies
restricting access to their own profiles.

### DEF02 — Duplicate profile record error

Problem:
Repeated profile updates produced a duplicate key error.

Resolution:
The REST request was updated to use merge-duplicates
behaviour when saving profile records.

Verification:
Repeated profile changes were tested successfully.

Related commit: a62688c

### IMP01 — Missing reservation contact number

Problem:
The original booking form did not collect a contact number.

Resolution:
A phone number field, client-side validation, server-side
validation and database storage were implemented.

Verification:
Empty, short, alphabetic and valid phone inputs were tested.
Database storage was also checked.

Related commits: efd6b3d and c51db62

## 6. Security and Data Protection

- Supabase authentication is used for account management.
- Password input is masked.
- Reservation row-level security is enabled.
- Reservation policies restrict authenticated users to
  their own records.
- The updated booking function validates phone numbers.
- Personal contact details should not be exposed in
  published testing evidence.

Cross-account access testing remains outstanding.
Phone validation checks format rather than ownership.
Older booking functions remain available for compatibility,
and the database phone column remains nullable.

## 7. Known Issues and Limitations

- Email verification redirects to localhost after confirmation.
- Login with the newly registered test account remains unresolved.
- Invalid email formats receive a generic error message.
- Phone number ownership is not verified.
- Customer name is validated but is not currently stored
  as a separate reservation field.
- Testing has primarily been performed on one Android device.
- Full automated, performance and security testing have
  not been completed.

## 8. Supporting Evidence

Application screenshots are available in:

../screenshots/

Relevant Git commits:

- 86d706e — Android application screenshot evidence
- a62688c — Profile upsert correction
- efd6b3d — Reservation phone number implementation
- c51db62 — Supabase phone number migration

Existing screenshots were captured before the latest
phone number feature and may not show the updated form.

## 9. Conclusion

Manual testing demonstrated successful operation of the
main reservation workflow, existing-account authentication,
profile management and phone number validation.

Defects discovered during testing informed improvements
to database permissions and profile update behaviour.

Further regression testing is required before final
submission, and outstanding limitations must be
communicated accurately in the technical report.

