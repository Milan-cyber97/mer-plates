
# MER PLATES — Project Overview, Requirements and System Design

**Module:** Software Engineering (CMS22202)  
**University:** Ravensbourne University London  
**Author:** Ruspa Bhattarai  
**Role:** Requirements Analysis and UML Design

## 1. Project Overview and Requirements

MER PLATES is an Android restaurant discovery and table reservation application developed as part of a collaborative software engineering project. It integrates restaurant browsing, menu viewing and table reservations into a single mobile application, addressing the inconvenience of using separate platforms. The documentation supports the requirements analysis and system design responsibilities of the module (Ravensbourne University London, 2026).

The application uses Python for application logic, Kivy for interface development and Supabase for cloud authentication and persistent data storage (Kivy, n.d.; Supabase, n.d.).

The principal stakeholders are customers, restaurant staff and developers. Customers require accessible restaurant information, straightforward reservations and secure account management. Restaurant staff benefit from accurate reservation records, although a dedicated staff interface remains outside the project scope. Developers require maintainable code, reliable integration and structured documentation.

The Software Requirements Specification defines sixteen functional requirements and nine non-functional requirements. Functional requirements cover registration, authentication, restaurant browsing, menu viewing, table selection, reservation creation, reservation viewing, cancellation, profile management, password changes and logout. Additional requirements address telephone number validation, future booking dates and times, table capacity, conflicting reservation prevention and table availability after cancellation (MER PLATES, 2026c).

Non-functional requirements address usability, security, privacy, performance, reliability, error handling, maintainability, compatibility and accessibility. Measurable targets include responding to 95% of cloud requests within three seconds under normal network conditions and achieving a minimum text contrast ratio of 4.5:1. These are proposed acceptance targets rather than verified achievements.

User stories and acceptance criteria define observable customer outcomes. The use case diagram establishes the functional boundaries of the application (Figure 1). The project excludes online payments, dedicated restaurant administration, iOS development and modification of existing reservations.

The Requirements Traceability Matrix connects all twenty-five requirements to design artefacts, implementation references and testing evidence (MER PLATES, 2026b). Testing documentation records twenty-two manual checks, comprising twenty full passes, one pass with an issue and one partial pass. Fifteen automated unit tests passed using mocked cloud interactions (MER PLATES, 2026d; MER PLATES, 2026e). These results support functional verification but do not establish complete security, performance or accessibility compliance.

**Figure 1: UML Use Case Diagram**

![MER PLATES Use Case Diagram](01-use-case-diagram.png)

## 2. System Design

The system design uses Unified Modeling Language (UML) to represent application behaviour, software structure and interactions (Object Management Group, 2017). Relational database modelling documents persistent data and relationships.

The application follows a modular structure in which Kivy screen classes manage user interactions, while MerPlatesCloud handles communication with Supabase. This separation supports maintainability and clearer allocation of responsibilities (MER PLATES, 2026a).

The activity diagram represents booking information entry, validation, table selection, confirmation and error handling. Decision points and UML activity final nodes illustrate successful and unsuccessful workflow termination (Figure 2).

**Figure 2: UML Booking Activity Diagram**

![MER PLATES Activity Diagram](02-booking-activity-diagram.png)

The class diagram represents selected attributes, methods and relationships between AuthScreen, RegisterScreen, BookingScreen, TableSelectionScreen, ReservationsScreenV2, ProfileScreen and MerPlatesCloud. Inheritance from Kivy's Screen class and dependencies on the cloud service illustrate the application structure (Figure 3).

**Figure 3: UML Class Diagram**

![MER PLATES Class Diagram](03-class-diagram.png)

The sequence diagram illustrates communication between the customer, BookingScreen, TableSelectionScreen, MerPlatesCloud and Supabase. Alternative fragments represent booking outcomes, while break fragments terminate invalid booking flows and failed availability requests (Figure 4).

**Figure 4: UML Booking Sequence Diagram**

![MER PLATES Sequence Diagram](04-booking-sequence-diagram.png)

The Entity Relationship Diagram represents selected PostgreSQL public tables and the authentication user reference. It includes profiles, restaurants, restaurant tables, reservations, menu items, favourites and restaurant opening hours (Figure 5).

Database inspection confirmed a guest-count constraint of one to ten and a GiST exclusion constraint preventing overlapping two-hour reservations for the same non-null table identifier. Back-to-back reservations are permitted. The nullable reservations.table_id attribute represents an optional logical relationship without a database foreign key constraint.

**Figure 5: Database Entity Relationship Diagram**

![MER PLATES Database ER Diagram](05-database-erd.png)

Reservation processing includes client-side and server-side validation of booking details, telephone numbers, future booking times and table capacity. Database constraint violations are handled through the booking function. Background threads support interface responsiveness during cloud requests.

Authentication limitations include unresolved email-confirmation redirects, generic invalid-email feedback and local session clearing during logout. Cross-account access control and simultaneous booking behaviour require further testing.

Collectively, the design artefacts establish traceability between requirements, implementation and testing evidence. They represent the current prototype rather than a production-ready system, acknowledging limitations in verified security, performance and reliability.

## References

Kivy (n.d.) *Kivy Documentation*. Available at: https://kivy.org/doc/stable/

MER PLATES (2026a) *Application source code, UML diagrams and database schema*. Available at: https://github.com/Milan-cyber97/mer-plates (Private group repository).

MER PLATES (2026b) *Requirements Traceability Matrix*. Internal group project documentation.

MER PLATES (2026c) *Software Requirements Specification*. Internal group project documentation.

MER PLATES (2026d) *Test Report*. Internal group project documentation. `evidence/testing/TEST_REPORT.md`.

MER PLATES (2026e) *Unit Test Report*. Internal group project documentation. `evidence/testing/UNIT_TEST_REPORT.md`.

Object Management Group (2017) *Unified Modeling Language, Version 2.5.1*. Available at: https://www.omg.org/spec/UML/2.5.1/

Ravensbourne University London (2026) *Software Engineering (CMS22202): Assessment Brief 2026–27*.

Supabase (n.d.) *Supabase Documentation*. Available at: https://supabase.com/docs

## Database Verification Evidence

- [Reservation database constraints](../../evidence/screenshots/supabase-reservation-constraints.png)
- [Two-hour booking overlap constraint](../../evidence/screenshots/supabase-booking-overlap-constraint.png)
