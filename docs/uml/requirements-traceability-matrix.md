# MER PLATES — Requirements Traceability Matrix

**Module:** Software Engineering (CMS22202)  
**University:** Ravensbourne University London  
**Author:** Ruspa Bhattarai  
**Role:** Requirements Analysis and UML Design  
**Version:** 1.0

## 1. Purpose

This Requirements Traceability Matrix (RTM) establishes traceability between the MER PLATES Software Requirements Specification, system design diagrams, application implementation and proposed verification activities.

The matrix supports requirements coverage, implementation review, testing and future maintenance.

## 2. Design Evidence Reference

| ID | Design Artefact |
|---|---|
| D-01 | UML Use Case Diagram |
| D-02 | UML Booking Activity Diagram |
| D-03 | UML Class Diagram |
| D-04 | UML Booking Sequence Diagram |
| D-05 | Database Entity Relationship Diagram |

## 3. Functional Requirements Traceability

| ID | Requirement | Design | Implementation Reference | Test ID | Status |
|---|---|---|---|---|---|
| FR-01 | Registration | D-01, D-03, D-05 | auth_screens.py — RegisterScreen.register(); cloud.py — register() | TC-01 | Code identified |
| FR-02 | Authentication | D-01, D-03 | auth_screens.py — AuthScreen.login(); cloud.py — login() | TC-02 | Code identified |
| FR-03 | Restaurant Browsing | D-01, D-05 | cloud.py — get_restaurants() | TC-03 | Partial verification |
| FR-04 | Restaurant Details and Menus | D-01, D-05 | cloud.py — get_menu_items() | TC-04 | Partial verification |
| FR-05 | Table Selection | D-01, D-02, D-03, D-04, D-05 | app.py — open_table_selection(); table_selection.py — select_table(); cloud.py — get_available_tables() | TC-05 | Code identified |
| FR-06 | Reservation Creation | D-01, D-02, D-03, D-04, D-05 | app.py — BookingScreen.confirm(); cloud.py — book_restaurant_table(); Supabase booking RPC | TC-06 | Code identified |
| FR-07 | View Reservations | D-01, D-03, D-05 | app.py — load_reservations(); cloud.py — get_reservations() | TC-07 | Code identified |
| FR-08 | Cancel Reservation | D-01, D-03, D-05 | app.py — cancel(); cloud.py — cancel_reservation() | TC-08 | Code identified |
| FR-09 | Profile Management | D-01, D-03, D-05 | profile_screen.py — show_personal(); cloud.py — update_full_name() | TC-09 | Code identified |
| FR-10 | Password Management | D-01, D-03 | profile_screen.py — show_settings(); cloud.py — change_password() | TC-10 | Code identified |
| FR-11 | Logout | D-01, D-03 | profile_screen.py — logout(); cloud.py — logout() | TC-11 | Code identified; session security requires testing |

## 4. Non-Functional Requirements Traceability

| ID | Category | Design Evidence | Implementation Evidence | Test ID | Status |
|---|---|---|---|---|---|
| NFR-01 | Usability | D-01, D-02 | Kivy navigation, booking controls and user feedback | TC-12 | Evaluation required |
| NFR-02 | Security | D-03, D-04 | Supabase authentication, access tokens and authenticated requests | TC-13 | Partially verified |
| NFR-03 | Privacy | D-03, D-05 | Authenticated cloud requests and user-linked database records | TC-14 | Access policies require verification |
| NFR-04 | Performance | D-04 | Background threads for network operations | TC-15 | Response-time target and measurement required |
| NFR-05 | Reliability | D-02, D-04, D-05 | Booking validation, reservation RPC and conflict exception handling | TC-16 | Integration testing required |
| NFR-06 | Error Handling | D-02, D-03, D-04 | CloudError, validation messages and exception handling | TC-17 | Code identified |
| NFR-07 | Maintainability | D-01–D-05 | Modular Python files, documentation and GitHub repository | TC-18 | Review required |
| NFR-08 | Compatibility | Not directly represented | Kivy application and buildozer.spec | TC-19 | Android device testing required |
| NFR-09 | Accessibility | D-02 (interaction flow only) | Text labels, visual feedback and navigation controls | TC-20 | Accessibility evaluation required |

## 5. User Story Traceability

| User Story | Related Requirements |
|---|---|
| US-01 — Account Registration | FR-01 |
| US-02 — Customer Login | FR-02 |
| US-03 — Restaurant Browsing | FR-03, FR-04 |
| US-04 — Table Reservation | FR-05, FR-06 |
| US-05 — Reservation Management | FR-07, FR-08 |
| US-06 — Profile Management | FR-09 |

FR-10 and FR-11 are independently specified functional requirements without dedicated user stories in the current SRS.

## 6. Proposed Verification and Test Cases

| Test ID | Requirement | Test Scenario | Expected Result |
|---|---|---|---|
| TC-01 | FR-01 | Register with valid customer details | Registration succeeds and confirmation instructions are displayed |
| TC-02 | FR-02 | Log in with valid credentials | Customer gains access to the application |
| TC-03 | FR-03 | Open restaurant discovery | Restaurant information is displayed |
| TC-04 | FR-04 | Open restaurant details and menu | Correct restaurant information and menu items are displayed |
| TC-05 | FR-05 | Attempt to select available, unavailable and undersized tables | Only available tables with sufficient capacity can be selected |
| TC-06 | FR-06 | Submit valid reservation details, including phone number | Reservation is stored and confirmation is displayed |
| TC-07 | FR-07 | Open My Reservations | Customer's existing reservations are displayed |
| TC-08 | FR-08 | Cancel an existing reservation | Reservation is removed and the displayed list is refreshed |
| TC-09 | FR-09 | Update the customer's full name | Updated name is saved and displayed |
| TC-10 | FR-10 | Change password using matching valid entries | Password is updated successfully |
| TC-11 | FR-11 | Log out and attempt to access protected functionality | Local session is cleared and protected access is denied |
| TC-12 | NFR-01 | Complete the main booking workflow | Navigation and instructions are understandable |
| TC-13 | NFR-02 | Attempt protected operations without authentication | Unauthenticated requests are rejected |
| TC-14 | NFR-03 | Attempt to access another customer's reservation using authorised test accounts | Unauthorised access and modification are prevented |
| TC-15 | NFR-04 | Measure restaurant retrieval and reservation response times | Results satisfy the agreed performance target |
| TC-16 | NFR-05 | Submit competing reservations for the same table and time | Conflicting reservations are prevented and records remain consistent |
| TC-17 | NFR-06 | Submit invalid details and simulate network failure | Appropriate error messages are displayed |
| TC-18 | NFR-07 | Review source organisation and documentation | Code and documentation support future maintenance |
| TC-19 | NFR-08 | Install and operate the application on supported Android devices | Core functionality operates correctly |
| TC-20 | NFR-09 | Evaluate text readability, colour contrast and navigation | Interface satisfies agreed accessibility criteria |

## 7. Requirements Coverage Summary

| Category | Specified | Mapped | Traceability Coverage |
|---|---:|---:|---:|
| Functional Requirements | 11 | 11 | 100% |
| Non-Functional Requirements | 9 | 9 | 100% |
| Total | 20 | 20 | 100% |

The matrix provides complete mapping coverage for the requirements specified in the current SRS. This percentage represents traceability coverage only and does not establish complete implementation or successful test execution.

## 8. Verification Limitations

- Restaurant browsing and menu presentation require further source-level and runtime verification.
- Supabase Row Level Security policies require independent verification.
- Performance targets and supported Android versions require team agreement.
- Accessibility and usability require structured evaluation.
- Proposed test cases have not been recorded as passed because execution evidence has not been supplied.
- Local logout behaviour is identified in the source code, but server-side session invalidation has not been established.
- Database relationship constraints must be verified where the ER diagram identifies logical references rather than confirmed foreign keys.

## 9. Conclusion

The Requirements Traceability Matrix establishes a structured relationship between the MER PLATES requirements, design artefacts, implementation references and proposed test cases.

It supports systematic verification, identifies areas requiring further evaluation and provides a foundation for maintaining requirements throughout the software development lifecycle.

## 10. References

MER PLATES (2026). Software Requirements Specification, application source code, Supabase database schema and system design diagrams. Internal group project documentation.

Ravensbourne University London (2026). Software Engineering (CMS22202): Assessment Brief 2026–27.
## Recorded Testing Evidence

### Manual Functional and Integration Testing

Source: evidence/testing/TEST_REPORT.md

- Test device: Redmi 12 Android
- Final regression testing: 26 November 2026
- Total recorded checks: 22
- Full passes: 20
- Pass with known issue: 1
- Partial passes: 1
- Full pass rate: 90.9%

### Automated Unit Testing

Source: evidence/testing/UNIT_TEST_REPORT.md

- Test date: 27 November 2026
- Testing framework: Python unittest and unittest.mock
- Total automated tests: 15
- Passed: 15
- Failed: 0
- Errors: 0
- Pass rate: 100%
- Execution time: 0.034 seconds

Automated testing covers authentication, session
management, password validation, profile validation,
profile upsert requests, restaurant ID validation,
table availability requests, reservation phone
payloads, cancellation requests, unauthenticated
request rejection, JSON response handling and
HTTP/network error handling.

### Testing Limitations

- Email verification redirects to localhost.
- Login with newly registered accounts remains unresolved.
- Invalid email formats receive generic error feedback.
- Cross-account security testing remains outstanding.
- Simultaneous reservation requests remain unverified.
- Phone number ownership is not verified.
- Performance testing remains incomplete.
- Manual testing primarily covers one Android device.
- Automated tests use mocked backend responses and
  do not verify live database transactions, RLS
  enforcement or Android user interface behaviour.

Passing automated unit tests must not be interpreted
as complete end-to-end system verification.

## Manual Test Traceability

| Test ID | Test Description | Requirement | Result |
|---|---|---|---|
| TC01 | Create reservation | FR-06, FR-07 | PASS |
| TC02 | Cancel reservation | FR-08 | PASS |
| TC03 | Register and verify email | FR-01 | PASS WITH ISSUE |
| TC04 | Existing account login | FR-02 | PASS |
| TC05 | Repeated profile updates | FR-09 | PASS |
| TC06 | Change password | FR-10 | PASS |
| TC07 | Logout | FR-11 | PASS |
| TC08 | Incorrect password | FR-02, NFR-06 | PASS |
| TC09 | Empty login fields | FR-02, NFR-06 | PASS |
| TC10 | Invalid email format | FR-02, NFR-06 | PARTIAL PASS |
| TC11 | Password masking | NFR-02 | PASS |
| TC12 | Missing customer name | FR-06, NFR-06 | PASS |
| TC13 | Empty phone number | FR-12 | PASS |
| TC14 | Phone number too short | FR-12 | PASS |
| TC15 | Letters in phone number | FR-12 | PASS |
| TC16 | Valid phone number | FR-12, FR-06 | PASS |
| TC17 | Database phone storage | FR-12, NFR-05 | PASS |
| TC18 | Past date validation | FR-13 | PASS |
| TC19 | Past time validation | FR-13 | PASS |
| TC20 | Table capacity validation | FR-05, FR-14 | PASS |
| TC21 | Booked table prevention | FR-05, FR-15 | PASS |
| TC22 | Cancellation and table release | FR-08, FR-16 | PASS |

Source: [Manual Testing Report](../../evidence/testing/TEST_REPORT.md)

The mappings identify relevant requirements supported
by recorded manual testing. They do not establish
complete verification of every mapped requirement.

TC21 verifies booked table prevention but does not
establish protection against simultaneous booking
requests.

## Automated Unit Test Traceability

| Automated Test Coverage | Related Requirement |
|---|---|
| Authentication and session management | FR-01, FR-02, FR-11, NFR-02 |
| Password validation | FR-10, NFR-02 |
| Profile validation and upsert requests | FR-09, NFR-05 |
| Restaurant ID validation | FR-04 |
| Table availability requests | FR-05 |
| Reservation phone number payload | FR-06, FR-12 |
| Reservation cancellation requests | FR-08 |
| Unauthenticated request rejection | NFR-02 |
| JSON response handling | NFR-05, NFR-06 |
| HTTP and network error handling | NFR-05, NFR-06 |

Source: [Automated Unit Testing Report](../../evidence/testing/UNIT_TEST_REPORT.md)

All 15 automated unit tests passed on 27 November 2026.

The mappings are based on documented test coverage
categories rather than individual test method names.

Mocked backend tests provide evidence of backend logic
and request handling but do not independently verify
live database transactions, row-level security,
Android UI behaviour or concurrent reservations.

## Overall Requirements Coverage

The updated requirements specification contains:

- 16 functional requirements (FR-01 to FR-16).
- 9 non-functional requirements (NFR-01 to NFR-09).
- 25 requirements in total.

The traceability matrix incorporates evidence from
22 manual checks and 15 automated unit tests.

### Outstanding Verification

| Requirement | Outstanding Verification |
|---|---|
| FR-01 | Email verification redirect |
| FR-02 | Newly registered account login |
| FR-03 | Dedicated restaurant browsing tests |
| FR-04 | Restaurant details and menu display tests |
| FR-11 | Server-side session invalidation |
| FR-15 | Simultaneous reservation requests |
| NFR-01 | Structured usability evaluation |
| NFR-02 | Comprehensive security testing |
| NFR-03 | Cross-account access testing |
| NFR-04 | Measured application response times |
| NFR-05 | Extended reliability testing |
| NFR-07 | Formal maintainability assessment |
| NFR-08 | Testing across additional Android devices |
| NFR-09 | Formal accessibility evaluation |

The available testing evidence supports the main
reservation workflow and backend request handling.

However, complete verification of all 25 requirements
has not yet been established. Outstanding limitations
must remain visible in the technical documentation.