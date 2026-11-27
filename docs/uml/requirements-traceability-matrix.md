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