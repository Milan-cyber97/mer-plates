# MER PLATES - Software Requirements Specification

**Module:** Software Engineering (CMS22202)
**University:** Ravensbourne University London
**Author:** Ruspa Bhattarai
**Role:** Requirements Analysis and UML Design
**Version:** 0.2
**Updated:** 5 December 2026

## 1. Introduction

MER PLATES is an Android restaurant discovery and table
reservation application developed as part of a Software
Engineering group project.

The application aims to provide a mobile platform where
customers can explore restaurants, view restaurant
information, make table reservations and manage their
profiles.

The system uses Python for application logic, Kivy for
the mobile user interface and Supabase for cloud-based
data management.

## 2. Problem Statement
Customers may experience difficulties when searching for suitable restaurants, accessing restaurant information and arranging table reservations through separate platforms.

MER PLATES aims to address this problem by providing restaurant discovery, table reservations and customer account management within a single mobile application.

The proposed solution aims to simplify the reservation process and improve the overall customer experience.
## 3. Project Objectives
The main objectives of MER PLATES are:

- Develop a functional Android restaurant reservation application.
- Provide a clear, accessible and user-friendly mobile interface.
- Support customer registration and authentication.
- Enable customers to discover restaurants and make table reservations.
- Support customer profile and reservation management.
- Store and retrieve application data using Supabase.
- Apply appropriate software engineering principles and collaborative development practices.
## 4. Stakeholder Analysis

The following stakeholders have been identified for the MER PLATES application.

| Stakeholder | Role | Needs and Expectations |
|---|---|---|
| Customers | Primary users | Easy registration, secure login, restaurant browsing, table booking and reservation management. |
| Restaurant Staff | Secondary stakeholders | Accurate reservation information and effective booking management. |
| Developers | Technical stakeholders | Maintainable code, reliable backend integration, clear documentation and version control. |

### 4.1 Customers

Customers are the primary users of the current prototype. They require a user-friendly application that allows them to discover restaurants, view menus, reserve tables and manage their reservations efficiently.

### 4.2 Restaurant Staff

Restaurant staff are identified as secondary stakeholders because they are affected by customer reservations and table availability.

A dedicated restaurant staff interface is not confirmed as part of the current implementation.

### 4.3 Developers

Developers are responsible for maintaining the application, managing technical requirements, ensuring reliable backend integration and supporting future improvements.

## 5. Functional Requirements

Functional requirements define the specific functions and operations that the MER PLATES application is expected to provide.

Each requirement is assigned a unique identifier to support system design, testing and requirements traceability.

| ID | Requirement | Description |
|---|---|---|
| FR-01 | Registration | The system shall allow customers to register using their name, email address and password. |
| FR-02 | Authentication | The system shall allow registered customers to log in using valid credentials. |
| FR-03 | Restaurant Browsing | The system shall allow customers to browse available restaurants. |
| FR-04 | Restaurant Details | The system shall display restaurant information and menu items. |
| FR-05 | Table Selection | The system shall allow customers to select an available restaurant table. |
| FR-06 | Reservation Creation | The system shall allow customers to submit booking details and create table reservations. |
| FR-07 | View Reservations | The system shall allow customers to view their existing reservations. |
| FR-08 | Cancel Reservation | The system shall allow customers to cancel their reservations. |
| FR-09 | Profile Management | The system shall allow customers to update their personal name. |
| FR-10 | Password Management | The system shall allow authenticated customers to change their password. |
| FR-11 | Logout | The system shall allow customers to log out, clear locally held authentication session information and return to the login screen. |
| FR-12 | Phone Number Validation | The system shall require a valid booking phone number containing 7–15 digits, allowing spaces and an optional leading plus sign. |
| FR-13 | Booking Date and Time Validation | The system shall reject past booking dates and times. |
| FR-14 | Table Capacity Validation | The system shall prevent customers from selecting tables with insufficient capacity for their party size. |
| FR-15 | Reservation Conflict Prevention | The system shall prevent conflicting reservations for the same restaurant table. |
| FR-16 | Table Availability After Cancellation | The system shall make a cancelled reservation's table available again for the relevant booking slot, provided no other reservation prevents availability. | 

These requirements define the expected functionality of the MER PLATES application and provide a foundation for UML modelling, acceptance criteria and system testing.

Implementation coverage and successful end-to-end operation require verification against the application source code and test results.



## 6. Non-Functional Requirements

Non-functional requirements define the quality attributes, operational constraints and expected behaviour of the MER PLATES application.

These requirements support the development of a secure, reliable, maintainable and user-friendly restaurant reservation system.

| ID | Category | Requirement |
|---|---|---|

| NFR-01 | Usability | At least 90% of participants in a planned usability evaluation should complete a reservation without assistance. |
| NFR-02 | Security | Protected backend requests shall require authentication, and password input fields shall mask entered characters. |
| NFR-03 | Privacy | Customers shall only be permitted to access and modify their own personal and reservation records. |
| NFR-04 | Performance | At least 95% of standard restaurant browsing and reservation requests should complete within 3 seconds under normal network conditions. |
| NFR-05 | Reliability | All successful reservation creation and cancellation operations in integration testing shall produce consistent application and database records. |
| NFR-06 | Error Handling | All tested invalid inputs and failed authentication, network and reservation operations shall display understandable error feedback. |
| NFR-07 | Maintainability | All source code changes shall be tracked through Git, with major changes supported by documentation and peer review. |
| NFR-08 | Compatibility | The main customer workflows should pass functional testing on at least two Android device configurations. |
| NFR-09 | Accessibility | Normal-sized text should achieve a minimum contrast ratio of 4.5:1, with readable labels and understandable navigation controls. |

The numerical usability, performance, compatibility
and accessibility targets are proposed acceptance
targets rather than verified achievements.

Further testing is required to establish whether
the application satisfies these targets.

These non-functional requirements represent the expected quality standards of the MER PLATES application.

Compliance with these requirements must be evaluated through appropriate testing. Performance targets and supported Android versions must be agreed upon by the development team before final validation.


## 7. User Stories and Acceptance Criteria

| ID | User Story | Acceptance Criteria |
|---|---|---|
| US-01 | As a customer, I want to register so that I can create an account. | Valid registration details are accepted. |
| US-02 | As a customer, I want to log in so that I can access my account. | Valid credentials allow access to the application. |
| US-03 | As a customer, I want to browse restaurants so that I can choose where to dine. | Restaurant information is displayed. |
| US-04 | As a customer, I want to reserve a table so that I can plan my visit. | A valid booking is stored successfully. |
| US-05 | As a customer, I want to view and cancel reservations so that I can manage my bookings. | Reservations are displayed and cancellation updates the relevant record. |
| US-06 | As a customer, I want to update my profile so that my information remains accurate. | Valid profile changes are saved. |
| US-07 | As a customer, I want to provide a valid phone number so that the restaurant can contact me about my reservation. | Phone numbers containing 7–15 digits are accepted, with spaces and an optional leading plus sign. Invalid phone numbers are rejected. |
| US-08 | As a customer, I want to select a future booking date and time. | Past booking dates and times are rejected with appropriate feedback. |
| US-09 | As a customer, I want to select a table suitable for my party size. | Tables with insufficient capacity cannot be selected. |
| US-10 | As a customer, I want to reserve a table without conflicting bookings. | A conflicting reservation for the same table is rejected and an appropriate error message is displayed. |
| US-11 | As a customer, I want cancelled reservations to release table availability. | After successful cancellation, the table becomes available for the relevant booking slot if no other reservation prevents availability. |


Acceptance criteria define expected outcomes.
They do not represent completed test results.

## 8. Project Scope

### 8.1 In Scope

- Android mobile application.
- Customer registration and authentication.
- Restaurant discovery and information.
- Restaurant menus and table selection.
- Reservation creation, viewing and cancellation.
- Customer profile and password management.
- Supabase backend integration.

### 8.2 Outside the Verified Scope

- Online payment processing.
- Dedicated restaurant staff dashboard.
- Restaurant owner administration portal.
- iOS application.
- Modification of existing reservations.

These features are not confirmed as implemented
and should not be presented as completed functionality.

## 9. Project Limitations

- The application is a university project prototype.
- Cloud-dependent features require a configured Supabase backend and internet connection.
- Core customer workflows have passed recorded desktop and Android regression testing.
- Production-level reliability and scalability have not been established.
- The final APK is a debug build intended for academic assessment and demonstration.

### Authentication and Security Status

Subsequent regression testing on 4 December 2026 recorded successful email confirmation, newly registered account login and invalid email rejection.

Database security hardening and local session-state improvements were implemented. Cross-account privacy checks passed within the documented testing scope.

Remaining limitations include:

- Server-side session invalidation has not been verified.
- Comprehensive direct API, RPC and database mutation isolation testing remains outstanding.
- Phone number validation checks format rather than ownership.
- Simultaneous conflicting reservation requests require further verification.
- Android security test SEC-02 remained inconclusive, although related automated and desktop checks passed.

### Non-Functional Verification Limitations

- The 90% unassisted reservation completion target has not been measured.
- The performance target of 95% of standard requests completing within three seconds has not been measured.
- Android testing was conducted on one physical device configuration rather than the two specified configurations.
- Formal measurement of the 4.5:1 text contrast target remains outstanding.
- Keyboard accessibility, responsive layouts and interface consistency require further improvement.
- Complete peer review coverage for major changes has not been established.

### Final Testing Evidence

The final security and regression report records:

- Automated unit tests: 27 of 27 passed.
- Desktop regression: 23 of 23 passed.
- Android regression: 31 of 32 passed, with one inconclusive check.

These results support academic demonstration within the documented testing scope but do not establish complete verification of every requirement.

Supporting documentation:

- [Requirements Traceability Matrix](requirements-traceability-matrix.md)
- [Final Android Regression](../../evidence/testing/FINAL_ANDROID_REGRESSION.md)
- [Final Security Regression](../../evidence/testing/FINAL_SECURITY_REGRESSION.md)
- [Usability and Accessibility Evaluation](../usability-evaluation/Usability_Accessibility_Report.md)

## 10. Requirements Traceability

| Requirement | Source File | Implementation Reference |
|---|---|---|
| FR-01 | auth_screens.py, cloud.py | RegisterScreen, register() |
| FR-02 | auth_screens.py, cloud.py | AuthScreen, login() |
| FR-03 | cloud.py | get_restaurants() |
| FR-04 | restaurant_details.py, cloud.py | get_menu_items() |
| FR-05 | app.py, table_selection.py | open_table_selection() |
| FR-06 | app.py, cloud.py | BookingScreen.confirm(), book_restaurant_table() |
| FR-07 | app.py, cloud.py | load_reservations(), get_reservations() |
| FR-08 | app.py, cloud.py | cancel(), cancel_reservation() |
| FR-09 | profile_screen.py, cloud.py | show_personal(), update_full_name() |
| FR-10 | profile_screen.py, cloud.py | show_settings(), change_password() |
| FR-11 | profile_screen.py, cloud.py | logout() |
| FR-12 | app.py, Supabase booking migration | validate_booking_details(), book_restaurant_table() |
| FR-13 | app.py, Supabase booking migration | validate_booking_details(), booking date and time validation |
| FR-14 | app.py, table_selection.py | display_tables(), BookingScreen.confirm() |
| FR-15 | cloud.py, Supabase booking migration | book_restaurant_table(), reservation conflict handling |
| FR-16 | app.py, cloud.py | cancel_reservation(), get_available_tables() |

## 11. References

MER PLATES (2026) Project README and application
source code. Internal group GitHub repository.
Available at:
https://github.com/Milan-cyber97/mer-plates

Ravensbourne University London (2026) Software
Engineering (CMS22202): Assessment Brief 2026-27.

