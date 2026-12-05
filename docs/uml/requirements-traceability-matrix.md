# MER PLATES — Requirements Traceability Matrix

**Module:** Software Engineering (CMS22202)  
**University:** Ravensbourne University London  
**Author:** Ruspa Bhattarai  
**Role:** Requirements Analysis and UML Design  
**Version:** 1.1
**Updated:** 5 December 2026
**Status:** Final academic submission review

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

PTC identifiers refer to proposed verification scenarios in Section 6. TC identifiers without a hyphen refer to executed manual tests. Automated evidence refers to documented unit test coverage using mocked backend responses.

| ID | Requirement | Design | Implementation Reference | Proposed Test ID | Executed Test Evidence | Verification Status |
|---|---|---|---|---|---|---|
| FR-01 | Registration | D-01, D-03, D-05 | auth_screens.py — RegisterScreen.register(); cloud.py — register() | PTC-01 | TC03; AR05–AR08; automated authentication tests | Passed subsequent registration and email confirmation checks |
| FR-02 | Authentication | D-01, D-03 | auth_screens.py — AuthScreen.login(); cloud.py — login() | PTC-02 | TC04, TC08–TC10; AR02–AR04, AR08; FT03–FT05 | Passed recorded login and email validation checks |
| FR-03 | Restaurant Browsing | D-01, D-05 | cloud.py — get_restaurants() | PTC-03 | FT07, FT08; AR09 | Passed recorded restaurant browsing checks |
| FR-04 | Restaurant Details and Menus | D-01, D-05 | cloud.py — get_menu_items() | PTC-04 | FT09; AR10; automated restaurant ID validation | Restaurant details and menu display supported by recorded tests |
| FR-05 | Table Selection | D-01, D-02, D-03, D-04, D-05 | app.py — open_table_selection(); table_selection.py — select_table(); cloud.py — get_available_tables() | PTC-05 | TC20, TC21; AR13, AR14; automated availability tests | Passed recorded table selection checks |
| FR-06 | Reservation Creation | D-01, D-02, D-03, D-04, D-05 | app.py — BookingScreen.confirm(); cloud.py — book_restaurant_table(); Supabase booking RPC | PTC-06 | TC01, TC12, TC16; AR11; SEC-11; automated payload tests | Passed recorded reservation creation checks |
| FR-07 | View Reservations | D-01, D-03, D-05 | app.py — load_reservations(); cloud.py — get_reservations() | PTC-07 | TC01; FT11; AR15; SEC-09 | Reservation viewing verified; earlier restaurant name display issue not confirmed resolved |
| FR-08 | Cancel Reservation | D-01, D-03, D-05 | app.py — cancel(); cloud.py — cancel_reservation() | PTC-08 | TC02, TC22; AR16, AR17; automated cancellation tests | Passed recorded cancellation checks |
| FR-09 | Profile Management | D-01, D-03, D-05 | profile_screen.py — show_personal(); cloud.py — update_full_name() | PTC-09 | TC05; AR08, AR18; automated profile tests | Passed recorded profile update checks |
| FR-10 | Password Management | D-01, D-03 | profile_screen.py — show_settings(); cloud.py — change_password() | PTC-10 | TC06; automated password validation tests | Passed earlier manual check; final-build retest not separately documented |
| FR-11 | Logout | D-01, D-03 | profile_screen.py — logout(); cloud.py — logout() | PTC-11 | TC07; AR19; SEC-03–SEC-10, SEC-12 | Local logout and session clearing verified; server-side invalidation unverified |
| FR-12 | Phone Number Validation | D-02, D-03, D-04, D-05 | app.py — validate_booking_details(); cloud.py — book_restaurant_table(); Supabase booking RPC | PTC-21 | TC13–TC17; automated phone payload tests | Recorded validation checks passed; complete boundary and format coverage not established |
| FR-13 | Future Booking Date and Time | D-02, D-03, D-04 | app.py — validate_booking_details(); Supabase booking RPC | PTC-22 | TC18, TC19; AR12 | Passed recorded past date and time rejection checks |
| FR-14 | Table Capacity Validation | D-02, D-03, D-04, D-05 | app.py — BookingScreen.confirm(); table_selection.py — display_tables(); Supabase booking RPC | PTC-23 | TC20; AR13 | Passed recorded table capacity checks |
| FR-15 | Conflicting Reservation Prevention | D-02, D-04, D-05 | cloud.py — get_available_tables(), book_restaurant_table(); Supabase reservation constraints | PTC-24 | TC21; AR14; database constraint evidence | Sequential conflict prevention passed; simultaneous requests unverified |
| FR-16 | Table Availability After Cancellation | D-03, D-05 | app.py — ReservationsScreenV2.cancel(); cloud.py — cancel_reservation(), get_available_tables() | PTC-25 | TC22; AR17 | Passed recorded cancellation and table release checks |

## 4. Non-Functional Requirements Traceability

| ID | Category | Design Evidence | Implementation Evidence | Proposed Test ID | Executed Test Evidence | Verification Status |
|---|---|---|---|---|---|---|
| NFR-01 | Usability | D-01, D-02 | Kivy navigation, booking controls and user feedback | PTC-12 | UA01–UA08; AR11, AR20 | Partially verified; 90% unassisted participant target not measured |
| NFR-02 | Security | D-03, D-04 | Supabase authentication, access tokens and authenticated requests | PTC-13 | TC11; automated authentication tests; final security regression | Partially verified; authentication and security hardening evidenced |
| NFR-03 | Privacy | D-03, D-05 | Authenticated cloud requests and user-linked database records | PTC-14 | Security evaluation; SEC-05–SEC-12; security hardening migration | Partially verified; tested account isolation passed, full mutation and RPC isolation unverified |
| NFR-04 | Performance | D-04 | Background threads for network operations | PTC-15 | No formal response-time measurements | Unverified; 95% within three seconds target not measured |
| NFR-05 | Reliability | D-02, D-04, D-05 | Booking validation, reservation RPC and conflict exception handling | PTC-16 | TC17; AR11, AR14, AR16, AR17; automated request tests | Partially verified; extended integration and concurrency testing outstanding |
| NFR-06 | Error Handling | D-02, D-03, D-04 | CloudError, validation messages and exception handling | PTC-17 | TC08–TC10, TC12; FT04, FT05; AR03, AR04, AR12; UA04; automated error tests | Partially verified; recorded validation checks passed, full error coverage not established |
| NFR-07 | Maintainability | D-01–D-05 | Modular Python files, documentation and GitHub repository | PTC-18 | Git repository; modular source files; documentation; PR #52 | Partially verified; complete peer review coverage not established |
| NFR-08 | Compatibility | Not directly represented | Kivy application and buildozer.spec | PTC-19 | Android packaging and final regression on Redmi 12, Android 15 | Partially verified; second Android configuration not tested |
| NFR-09 | Accessibility | D-02 (interaction flow only) | Text labels, visual feedback and navigation controls | PTC-20 | UA01–UA08 | Partially verified; contrast ratio and formal accessibility compliance unverified |

Executed evidence includes the initial manual and automated tests, functional and usability evaluations, Android packaging regression and final security regression. Recorded manual passes and successful mocked unit tests provide evidence of specific behaviours but do not establish complete verification of every requirement.


## 5. User Story Traceability

| User Story | Related Requirements |
|---|---|
| US-01 — Account Registration | FR-01 |
| US-02 — Customer Login | FR-02 |
| US-03 — Restaurant Browsing | FR-03, FR-04 |
| US-04 — Table Reservation | FR-05, FR-06 |
| US-05 — Reservation Management | FR-07, FR-08 |
| US-06 — Profile Management | FR-09 |
| US-07 — Phone Number Validation | FR-12 |
| US-08 — Future Booking Date and Time | FR-13 |
| US-09 — Table Capacity Validation | FR-14 |
| US-10 — Conflicting Reservation Prevention | FR-15 |
| US-11 — Table Availability After Cancellation | FR-16 |

FR-10 and FR-11 are independently specified functional requirements without dedicated user stories in the current SRS.

## 6. Proposed Verification and Test Cases

The following table defines planned verification scenarios and expected results. The prefix PTC identifies proposed test cases and distinguishes them from the executed manual test cases (TC01–TC22) documented in TEST_REPORT.md and the 15 automated unit tests documented in UNIT_TEST_REPORT.md.

These proposed scenarios do not independently establish that testing has been completed. Actual execution results are documented separately in the testing evidence sections.

| Proposed Test ID | Requirement | Test Scenario | Expected Result |
|---|---|---|---|
| PTC-01 | FR-01 | Register with valid customer details | Registration succeeds and confirmation instructions are displayed |
| PTC-02 | FR-02 | Log in with valid credentials | Customer gains access to the application |
| PTC-03 | FR-03 | Open restaurant discovery | Restaurant information is displayed |
| PTC-04 | FR-04 | Open restaurant details and menu | Correct restaurant information and menu items are displayed |
| PTC-05 | FR-05 | Attempt to select available, unavailable and undersized tables | Only available tables with sufficient capacity can be selected |
| PTC-06 | FR-06 | Submit valid reservation details, including phone number | Reservation is stored and confirmation is displayed |
| PTC-07 | FR-07 | Open My Reservations | Customer's existing reservations are displayed |
| PTC-08 | FR-08 | Cancel an existing reservation | Reservation is removed and the displayed list is refreshed |
| PTC-09 | FR-09 | Update the customer's full name | Updated name is saved and displayed |
| PTC-10 | FR-10 | Change password using matching valid entries | Password is updated successfully |
| PTC-11 | FR-11 | Log out and attempt to access protected functionality | Local session is cleared and protected access is denied |
| PTC-12 | NFR-01 | Complete the main booking workflow | Navigation and instructions satisfy the specified usability target |
| PTC-13 | NFR-02 | Attempt protected operations without authentication | Unauthenticated requests are rejected |
| PTC-14 | NFR-03 | Attempt to access another customer's reservation using authorised test accounts | Unauthorised access and modification are prevented |
| PTC-15 | NFR-04 | Measure restaurant retrieval and reservation response times | Results satisfy the specified performance target |
| PTC-16 | NFR-05 | Submit competing reservations for the same table and time | Conflicting reservations are prevented and records remain consistent |
| PTC-17 | NFR-06 | Submit invalid details and simulate network failure | Appropriate error messages are displayed |
| PTC-18 | NFR-07 | Review source organisation and documentation | Code and documentation support future maintenance |
| PTC-19 | NFR-08 | Install and operate the application on supported Android devices | Core functionality operates correctly |
| PTC-20 | NFR-09 | Evaluate text readability, colour contrast and navigation | Interface satisfies the specified accessibility criteria |
| PTC-21 | FR-12 | Submit missing, invalid and valid phone numbers | Invalid numbers are rejected and valid numbers are accepted and stored |
| PTC-22 | FR-13 | Attempt reservations using past and future booking dates and times | Past booking dates and times are rejected |
| PTC-23 | FR-14 | Attempt to reserve a table with insufficient capacity | Tables with insufficient capacity cannot be booked |
| PTC-24 | FR-15 | Attempt to create conflicting reservations for the same table | Conflicting reservations are rejected |
| PTC-25 | FR-16 | Cancel a reservation and request availability for the released table | The table becomes available again for the relevant booking period |

## 7. Requirements Coverage Summary

| Category | Specified | Mapped | Traceability Coverage |
|---|---:|---:|---:|
| Functional Requirements | 16 | 16 | 100% |
| Non-Functional Requirements | 9 | 9 | 100% |
| Total | 25 | 25 | 100% |

The matrix provides complete mapping coverage for all 25 requirements specified in the current SRS, comprising 16 functional requirements and 9 non-functional requirements. This percentage represents traceability coverage only and does not establish complete implementation or successful test execution.

## 8. Verification Limitations

- The 90% unassisted usability completion target has not been measured.
- The performance target of 95% of standard requests completing within three seconds remains unverified.
- Android testing was conducted on one physical device configuration.
- Formal text contrast measurements and accessibility compliance remain unverified.
- Cross-account privacy checks passed within the tested scope; comprehensive API, RPC and database mutation isolation testing remains outstanding.
- Server-side session invalidation remains unverified.
- Simultaneous reservation requests and extended integration reliability require further testing.
- Complete phone number format and boundary coverage has not been established. Phone ownership is outside the format-validation requirement.
- Database relationships identified as logical references rather than confirmed foreign keys require further verification.
- Complete peer review coverage has not been established.
- The APK is an academic demonstration debug build, not a production release.

## 9. Conclusion

All 16 functional requirements and 9 non-functional requirements are mapped, achieving 100% requirements traceability coverage.

The recorded manual, automated, functional, security and Android regression results provide evidence of the application's core customer workflows and security improvements.

The final regression report records 27 of 27 automated tests, 23 of 23 desktop checks and 31 of 32 Android checks passing, with one inconclusive Android security check.

The application is suitable for academic demonstration within the documented testing scope. Complete verification of every requirement and production readiness have not been established.

## 10. References

MER PLATES (2026). Software Requirements Specification, application source code, Supabase database schema and system design diagrams. Internal group project documentation.

Ravensbourne University London (2026). Software Engineering (CMS22202): Assessment Brief 2026–27.

- [Manual Testing Report](../../evidence/testing/TEST_REPORT.md)
- [Automated Unit Testing Report](../../evidence/testing/UNIT_TEST_REPORT.md)

## 11. Recorded Testing Evidence

### 11.1 Manual Functional and Integration Testing

Source: [Manual Testing Report](../../evidence/testing/TEST_REPORT.md)

- Test device: Redmi 12 Android
- Final regression testing: 26 November 2026
- Total recorded checks: 22
- Full passes: 20
- Pass with known issue: 1
- Partial passes: 1
- Full pass rate: 90.9%

### 11.2 Automated Unit Testing

Source: [Automated Unit Testing Report](../../evidence/testing/UNIT_TEST_REPORT.md)

- Test date: 27 November 2026
- Testing framework: Python unittest and unittest.mock
- Total automated tests: 15
- Passed: 15
- Failed: 0
- Errors: 0
- Pass rate: 100%
- Execution time: 0.034 seconds

Automated tests use mocked backend responses. They provide evidence of backend logic and request handling but do not independently verify live database transactions, row-level security enforcement, Android user interface behaviour or concurrent reservations.

## 12. Manual Test Traceability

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

These mappings represent recorded manual test execution rather than the proposed verification scenarios listed in Section 6.

TC21 verifies booked table prevention but does not establish protection against simultaneous booking requests.

## 13. Automated Unit Test Traceability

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

The mappings are based on documented test coverage categories rather than individual test method names.

## 14. Final Regression and Outstanding Verification

### Final Testing Summary

| Testing Stage | Total | Passed | Other Results |
|---|---:|---:|---|
| Initial manual testing, 26 November | 22 | 20 full passes | 1 pass with issue; 1 partial pass |
| Initial automated testing, 27 November | 15 | 15 | None |
| Android packaging regression, 4 December | 20 | 20 | None |
| Final automated testing, 4 December | 27 | 27 | None |
| Final desktop regression, 4 December | 23 | 23 | None |
| Final Android regression, 4 December | 32 | 31 | 1 inconclusive |

The final Android regression achieved a reported pass rate of 96.88%. SEC-02 was inconclusive because the background request completed too quickly for the behaviour to be observed. Related automated and desktop checks passed.

These testing stages include repeated checks across different builds and must not be combined into a single pass rate.

### Security and Privacy Improvements

The final security regression report records:

- Row Level Security enabled across nine application tables.
- All 54 targeted unnecessary privilege combinations disabled.
- Improved account switching and local session clearing.
- Previous customer booking, reservation and profile information cleared.
- Protection against outdated background request callbacks.
- Successful cross-account privacy regression within the tested scope.

The database security changes are documented in the security hardening migration.

### Outstanding Verification

| Requirement | Remaining Verification |
|---|---|
| FR-07 | Confirm resolution of the earlier restaurant name display issue |
| FR-10 | Dedicated password change retest on the final build |
| FR-11 | Server-side session invalidation, beyond the specified local logout requirement |
| FR-12 | Complete phone number boundary and permitted-format testing |
| FR-15 | Simultaneous conflicting reservation requests |
| NFR-01 | Measure the 90% unassisted usability completion target |
| NFR-02 | Extended security and API/RPC testing |
| NFR-03 | Comprehensive cross-account access and mutation isolation |
| NFR-04 | Measure the 95% within three seconds performance target |
| NFR-05 | Extended integration and concurrent reservation reliability |
| NFR-06 | Complete error handling coverage |
| NFR-07 | Verify major-change documentation and peer review coverage |
| NFR-08 | Test a second Android device configuration |
| NFR-09 | Measure 4.5:1 text contrast and evaluate accessibility limitations |

### Supporting Evidence

- [Software Requirements Specification](requirements.md)
- [Initial Manual Testing Report](../../evidence/testing/TEST_REPORT.md)
- [Initial Automated Unit Testing Report](../../evidence/testing/UNIT_TEST_REPORT.md)
- [Android Packaging Regression](../../evidence/testing/FINAL_ANDROID_REGRESSION.md)
- [Final Security and Regression Report](../../evidence/testing/FINAL_SECURITY_REGRESSION.md)
- [Functional Testing Report](../functional-testing/Functional_Testing_Report.md)
- [Security Evaluation Report](../security-evaluation/Security_Evaluation_Report.md)
- [Usability and Accessibility Evaluation](../usability-evaluation/Usability_Accessibility_Report.md)
- [Database Security Hardening Migration](../../supabase/migrations/20261204_security_hardening.sql)

The earlier reports are retained as historical evidence. Later regression results supplement the original observations without changing the historical test outcomes.
