# MER PLATES — Project Overview, Requirements and System Design

**Module:** Software Engineering (CMS22202)  
**University:** Ravensbourne University London  
**Author:** Ruspa Bhattarai  
**Role:** Requirements Analysis and UML Design

## 1. Project Overview and Requirements

MER PLATES is an Android restaurant discovery and table reservation application developed as part of a collaborative software engineering project. The application addresses the inconvenience customers may experience when searching for restaurants, accessing menus and arranging reservations through separate platforms. Its primary objective is to integrate these activities into a single mobile application, providing a convenient and consistent customer experience.

The application uses Python for application logic, Kivy for interface development and Supabase for cloud-based authentication and database management. These technologies support the development of an integrated mobile application with persistent data storage.

Requirements analysis identified customers, restaurant staff and developers as the principal stakeholders. Customers require accessible restaurant information, straightforward reservations and secure account management. Restaurant staff benefit from accurate reservation records, although a dedicated staff interface remains outside the verified project scope. Developers require maintainable source code, reliable integration and structured documentation.

The Software Requirements Specification defines eleven functional requirements and nine non-functional requirements. Functional requirements include customer registration, authentication, restaurant browsing, menu viewing, table selection, reservation creation, reservation viewing, cancellation, profile management, password changes and logout. Each requirement has a unique identifier to support implementation tracking and verification.

Non-functional requirements address usability, security, privacy, performance, reliability, error handling, maintainability, compatibility and accessibility. These requirements establish expected quality standards beyond basic functionality. Performance thresholds and supported Android versions require further agreement and validation.

User stories and acceptance criteria were developed to express customer expectations and define observable outcomes. The UML use case diagram illustrates interactions between customers and the system, establishing the functional boundaries of the application (Figure 1).

The project scope excludes online payments, dedicated restaurant administration, iOS development and modification of existing reservations. Establishing these boundaries supports realistic development priorities and reduces uncontrolled scope expansion.

A Requirements Traceability Matrix connects all twenty specified requirements to relevant design artefacts, implementation references and proposed test cases. This approach supports systematic verification and helps identify incomplete or insufficiently validated functionality.

Although the requirements are fully mapped within the traceability matrix, this does not establish successful implementation or test execution. Further integration, security, usability and accessibility testing is necessary to evaluate compliance and determine whether the prototype satisfies stakeholder expectations.

**Figure 1: UML Use Case Diagram**

![MER PLATES Use Case Diagram](uml/01-use-case-diagram.png)

## 2. System Design

The MER PLATES system design uses UML modelling and relational database representation to document application behaviour, software structure and data relationships. These models provide a shared understanding of the system and support communication between development team members.

The application follows a modular structure in which Kivy screen classes manage user interactions, while the MerPlatesCloud class provides communication with Supabase. This separation reduces direct coupling between interface components and backend operations, supporting maintainability and clearer allocation of responsibilities.

The activity diagram represents the restaurant reservation workflow, including booking information entry, validation, table selection, confirmation and error handling (Figure 2). Decision points illustrate how invalid information, unavailable tables and unsuccessful reservation requests interrupt the booking process.

**Figure 2: UML Booking Activity Diagram**

![MER PLATES Activity Diagram](uml/02-booking-activity-diagram.png)

The class diagram describes the structural relationships between core application classes, including AuthScreen, RegisterScreen, BookingScreen, TableSelectionScreen, ReservationsScreenV2, ProfileScreen and MerPlatesCloud (Figure 3). Inheritance from Kivy's Screen class and dependencies on the cloud service demonstrate how interface components interact with shared backend functionality.

**Figure 3: UML Class Diagram**

![MER PLATES Class Diagram](uml/03-class-diagram.png)

The sequence diagram illustrates communication between the customer, BookingScreen, TableSelectionScreen, MerPlatesCloud and Supabase during reservation creation (Figure 4). It documents the chronological exchange of availability requests, table selection information and booking confirmation messages. Alternative interaction fragments represent successful and unsuccessful outcomes.

**Figure 4: UML Booking Sequence Diagram**

![MER PLATES Sequence Diagram](uml/04-booking-sequence-diagram.png)

The Entity Relationship Diagram represents the PostgreSQL database structure managed through Supabase (Figure 5). It includes profiles, restaurants, restaurant tables, reservations, menu items, favourites, restaurant opening hours and the authentication user reference. Primary keys, foreign keys, nullable attributes and relationship cardinalities document the organisation of persistent data. Unconfirmed database constraints are distinguished from verified relationships.

**Figure 5: Database Entity Relationship Diagram**

![MER PLATES Database ER Diagram](uml/05-database-erd.png)

Reservation processing includes client-side validation and server-side checks for authentication, future booking times, telephone numbers and suitable table capacity. The booking function also handles database constraint violations associated with conflicting reservations. Background threads support interface responsiveness during cloud requests.

Authentication tokens support protected backend communication; however, database access policies and complete security behaviour require further verification.

The design artefacts collectively establish traceability between requirements and implementation. They also provide a foundation for testing, identifying design inconsistencies and supporting future development. The models represent the current prototype rather than an assumed production-ready system, acknowledging limitations in verified security, performance and reliability.

## References

MER PLATES (2026) *Software Requirements Specification*. Internal group project documentation.

MER PLATES (2026) *Application source code, UML diagrams and database schema*. Available at: https://github.com/Milan-cyber97/mer-plates (Private group repository).

MER PLATES (2026) *Requirements Traceability Matrix*. Internal group project documentation.

Ravensbourne University London (2026) *Software Engineering (CMS22202): Assessment Brief 2026–27*.

Object Management Group (2017) *Unified Modeling Language, Version 2.5.1*. Available at: https://www.omg.org/spec/UML/2.5.1/

Supabase (n.d.) *Supabase Documentation*. Available at: https://supabase.com/docs

Kivy (n.d.) *Kivy Documentation*. Available at: https://kivy.org/doc/stable/