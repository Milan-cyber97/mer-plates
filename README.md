# MER PLATES

### Luxury Restaurant Discovery & Reservation Application

MER PLATES is an Android restaurant discovery and table
reservation application developed as a university Software
Engineering group project.

| Academic information | Details |
|---|---|
| University | Ravensbourne University London |
| Module | Software Engineering (CMS22202) |
| Academic year | 2026–2027 |
| Application version | 0.1 |
| Project status | Tested academic prototype |

## Project Objectives

- Develop a functional Android restaurant reservation application.
- Provide an intuitive, premium-inspired mobile interface.
- Support customer authentication and profile management.
- Enable restaurant discovery and table reservations.
- Maintain consistent reservation data through a cloud backend.
- Apply professional software engineering practices.

## Main Features

### Authentication

- Customer registration and login.
- Email verification and confirmation.
- Email format validation.
- Password management.
- Logout and protected-screen navigation.

### Restaurant Discovery

- Restaurant browsing and search.
- Cuisine filtering.
- Restaurant information and images.
- Restaurant menu viewing.

### Table Reservations

- Restaurant and table selection.
- Customer phone number format validation.
- Date, time and guest-count validation.
- Table capacity filtering.
- Prevention of conflicting table reservations.
- Reservation history and cancellation.
- Table availability updates following cancellation.

### Profile Management

- Customer profile information.
- Personal information updates.
- Password change functionality.
- Account-specific session-state cleanup.

### Interface Design

- Luxury-inspired visual styling.
- Gold-themed navigation components.
- Mobile-focused layouts.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Kivy | Mobile user interface |
| Supabase | Authentication and cloud database |
| PostgreSQL | Relational data and database constraints |
| Buildozer | Android APK packaging |
| unittest | Automated testing |
| Git | Version control |
| GitHub | Collaboration and project management |
| GitHub Actions | Continuous integration |
| Ubuntu / WSL | Development and build environment |
| ADB | Android installation and testing |

## System Architecture

The application uses a Python and Kivy client connected
to Supabase authentication and database services.

Interface screens handle customer interaction, while
cloud.py manages backend communication. Database policies
and constraints provide additional access control and
reservation integrity.

Background requests are used to reduce interface blocking.
A session guard coordinates tracked requests during
authentication and logout.

## Project Structure

```text
mer-plates/
├── app.py
├── auth_screens.py
├── cloud.py
├── booking_ui_v2.py
├── explore_screen.py
├── gold_navigation.py
├── home_v2.py
├── mer_design.py
├── profile_screen.py
├── reservations_ui_v2.py
├── restaurant_details.py
├── restaurant_menu.py
├── table_selection.py
├── session_guard.py
├── assets/
├── docs/
├── evidence/
├── supabase/
│   └── migrations/
├── tests/
├── buildozer.spec
└── README.md
```

Selected application files and supporting directories
are shown above.

## Development Setup

### Prerequisites

- Python 3 and Kivy.
- Ubuntu or a compatible Linux environment.
- Buildozer and Android build dependencies.
- A correctly configured Supabase backend.
- An Android device or compatible emulator.
- Android Debug Bridge for device testing.

The final Android build used a Python 3.12 host
environment, Buildozer 1.6.0 and OpenJDK 17.

### Running Automated Tests

From the project directory, with the development
environment activated:

```bash
python -m unittest discover -s tests -v
```

### Building the Android APK

With the appropriate Buildozer environment activated:

```bash
buildozer android debug
```

The generated APK is placed in the bin/ directory.

### Installing the Android APK

Enable USB debugging and connect an authorised device.

```bash
adb devices
adb install -r bin/merplates-0.1-arm64-v8a-debug.apk
```

Alternatively, the separately supplied submission APK
can be installed using:

```bash
adb install -r MER_PLATES_v0.1.apk
```

Internet connectivity and an available Supabase backend
are required for cloud-dependent functionality.

## Final Submission APK

| Property | Value |
|---|---|
| Filename | MER_PLATES_v0.1.apk |
| Application version | 0.1 |
| Version code | 10241 |
| Package | org.merplates.merplates |
| Source commit | 376521b |
| Build type | Debug |
| File size | 35,441,757 bytes (33.8 MiB) |
| Architecture | arm64-v8a |
| Minimum Android SDK | 24 |
| Target Android SDK | 33 |
| Compile Android SDK | 33 |
| Declared permission | INTERNET |
| Android backup | Disabled |
| Tested device | Redmi 12, Android 15 |

### SHA-256 Checksum

```text
237e065393899b2c6c74ac0ab0c0f2573b3cf1e9ddbae7c7a3970d41a2eeb483
```

Verify the supplied APK using:

```bash
sha256sum MER_PLATES_v0.1.apk
```

The final submission APK is supplied separately from
the source repository. Its checksum and manifest were
verified on 4 December 2026.

## Backend Integration and Security

MER PLATES uses Supabase for authentication, profiles,
restaurant information, menus and reservations.

Security and data integrity measures include:

- Row Level Security enabled on all nine application tables.
- Ownership-based reservation and profile access policies.
- Database constraints supporting reservation integrity.
- Removal of unnecessary database privileges.
- Removal of redundant and overly permissive SELECT policies.
- Customer-specific state cleared during logout.
- Background request protection during account switching.
- Android application backup disabled.

Database migrations:

- [Reservation phone number migration](supabase/migrations/20261123_add_reservation_phone.sql)
- [Database security hardening](supabase/migrations/20261204_security_hardening.sql)

These migrations require an existing database schema.
They are not a complete standalone backend deployment.

A configured Supabase project, appropriate access policies
and email confirmation configuration are required.
Privileged credentials must not be committed to the repository.

## Final Testing Results

Final regression testing was completed on 4 December 2026.

| Test category | Total | Passed | Failed | Inconclusive |
|---|---:|---:|---:|---:|
| Automated unit tests | 27 | 27 | 0 | 0 |
| Desktop regression | 23 | 23 | 0 | 0 |
| Android authentication | 8 | 8 | 0 | 0 |
| Android core functionality | 11 | 11 | 0 | 0 |
| Android security regression | 13 | 12 | 0 | 1 |
| Final Android total | 32 | 31 | 0 | 1 |

The final Android regression achieved a confirmed pass
rate of 96.88%, with no observed failures.

One Android check was inconclusive because a background
request completed too quickly to observe logout protection.
Related automated and desktop checks passed.

Cross-account regression testing confirmed that previous
customer booking information, reservation history and
profile information were not displayed to the second
account during the tested account-switching workflow.

Manual results represent developer-reported observations,
not independent certification or complete security coverage.

Earlier testing results are retained in the historical
testing reports to demonstrate development progression.

## Requirements and System Design

- [Software requirements specification](docs/uml/requirements.md)
- [Requirements traceability matrix](docs/uml/requirements-traceability-matrix.md)
- [Requirements and system design report](docs/uml/requirements-system-design-report.md)
- [Use case diagram](docs/uml/01-use-case-diagram.png)
- [Booking activity diagram](docs/uml/02-booking-activity-diagram.png)
- [Class diagram](docs/uml/03-class-diagram.png)
- [Booking sequence diagram](docs/uml/04-booking-sequence-diagram.png)
- [Database entity relationship diagram](docs/uml/05-database-erd.png)

## Assessment Evidence

### Testing and Evaluation

- [Final security and regression report](evidence/testing/FINAL_SECURITY_REGRESSION.md)
- [Earlier Android packaging and regression report](evidence/testing/FINAL_ANDROID_REGRESSION.md)
- [Formal testing report](evidence/testing/TEST_REPORT.md)
- [Unit testing report](evidence/testing/UNIT_TEST_REPORT.md)
- [Functional testing report](docs/functional-testing/Functional_Testing_Report.md)
- [Security evaluation](docs/security-evaluation/Security_Evaluation_Report.md)
- [Usability and accessibility evaluation](docs/usability-evaluation/Usability_Accessibility_Report.md)
- [Defect register](docs/testing-evidence/Defect_Register.md)
- [Master evidence index](docs/testing-evidence/Master_Evidence_Index.md)
- [Application screenshots](evidence/screenshots/)

### Project Management

- [Sprint plan](evidence/planning/SPRINT_PLAN.md)
- [Risk and change register](evidence/planning/RISK_AND_CHANGE_REGISTER.md)
- [Collaboration policy](evidence/planning/COLLABORATION_POLICY.md)

### Professional Practice

- [Professional practice and reflection](docs/professional-practice/Professional_Practice_and_Reflection.md)
- [Technical contribution](docs/report/technical-contribution.md)
- [Harvard references](docs/professional-practice/Harvard_References.md)

Historical reports may describe issues subsequently
resolved. The final security regression report records
the latest verified build results.

## Team Collaboration

| Team member | Primary responsibilities |
|---|---|
| Milan | Technical leadership, implementation, backend integration, Android packaging and technical testing |
| Ruspa Bhattarai | Requirements analysis, system design, UML diagrams and traceability |
| Erika Shrestha | Functional testing, security evaluation, usability evaluation and presentation preparation |

The team uses GitHub issues, feature branches, pull
requests, peer reviews and automated CI checks to
support collaboration and development traceability.

Review records and documented process limitations
are retained as part of the assessment evidence.

## Known Limitations

- The application is an educational prototype rather
  than a production-ready service.
- The supplied APK is a debug build.
- Final physical-device testing was limited to one
  Android device.
- One Android background-request protection check
  remained inconclusive.
- Direct API isolation and RPC security require
  further independent verification.
- Comprehensive concurrent booking and penetration
  testing have not been established.
- Performance, accessibility and usability require
  broader evaluation.
- Phone number validation checks format rather
  than ownership.
- Customer name is validated but not separately
  stored in reservation records.
- Backend and email confirmation configuration
  are required for cloud functionality.
- Database migrations do not reproduce the complete
  backend environment.

## Project Status

**Final Android prototype developed, security improvements
implemented, regression testing completed and submission
APK verified.**

Final assessment documentation and presentation
preparation are ongoing.

## Licence

Developed for educational purposes. No open-source
licence has been specified.
