
# MER PLATES
### Luxury Restaurant Discovery & Reservation Application

MER PLATES is an Android restaurant discovery and table reservation application developed as a university Software Engineering group project.

The application provides a premium-inspired mobile experience where users can explore restaurants, view restaurant information, manage their profiles and make table reservations.

## Project Objectives

- Develop a functional Android restaurant reservation application.
- Provide a clear and user-friendly mobile interface.
- Support user registration and authentication.
- Enable restaurant discovery and table booking.
- Store and retrieve application data using a cloud backend.
- Apply software engineering principles throughout development.

## Main Features

### User Authentication
- User registration and login.
- Account-related screens and navigation.
- Password management functionality.

### Restaurant Discovery
- Home and restaurant exploration screens.
- Restaurant information and details.
- Navigation between restaurant listings and booking screens.

### Table Reservations
- Restaurant booking interface.
- Reservation information and management.
- Reservation cancellation functionality.
- Customer phone number collection and format validation.
- Past date and time validation.
- Table capacity filtering.
- Prevention of selecting already booked tables.
- Automatic table availability updates after cancellation.

### User Profile
- Profile screen.
- Edit personal information.
- Change password interface.

### Interface Design
- Luxury-inspired visual styling.
- Gold-themed navigation components.
- Mobile-focused layouts.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Kivy | Android user interface |
| Supabase | Cloud backend and application data |
| Buildozer | Android APK packaging |
| Git | Version control |
| GitHub | Source code hosting and collaboration |
| Ubuntu / WSL | Development and Android build environment |
| ADB | Android device installation and testing |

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
├── buildozer.spec
└── README.md
```

## Development Setup

The Android application is developed using Python and Kivy and packaged with Buildozer.

### Prerequisites

- Python 3
- Kivy
- Buildozer and its Android build dependencies
- An Ubuntu or compatible Linux environment
- A configured Supabase backend
- An Android device or emulator for testing

### Building the Android APK

From the project directory, with the appropriate Buildozer environment activated:

```bash
buildozer android debug
```

The generated APK is placed in the `bin/` directory.

### Installing on an Android Device

With Android debugging enabled and an authorised device connected through ADB:

```bash
adb devices
adb install -r bin/merplates-0.1-arm64-v8a-debug.apk
```

The APK filename may vary depending on the build configuration.

## Backend Integration

MER PLATES uses Supabase for cloud-based application functionality.

The backend integration is implemented in `cloud.py`, while the interface screens use application logic to interact with relevant backend services.

Deployment requires a correctly configured Supabase project and suitable access policies. Sensitive credentials must not be committed to the repository.

The reservation phone number migration is documented in
`supabase/migrations/20261123_add_reservation_phone.sql`.

This migration requires the existing Supabase database schema.
Reservation row-level security policies restrict authenticated
users to their own reservation records.

## Testing

The application has been manually tested on a Redmi 12
Android device using an APK packaged with Buildozer.

### Recorded Testing Results

| Result | Count |
|---|---:|
| Full passes | 20 |
| Pass with known issue | 1 |
| Partial pass | 1 |
| Total recorded checks | 22 |

Full pass rate: 90.9%.

Testing covered authentication, profile management,
password changes, reservation creation and cancellation,
phone number validation, database storage, date and time
validation, table capacity and booked table availability.

All five planned final regression tests passed on
26 November 2026.

These results represent recorded manual checks rather
than complete system or security coverage.

### Assessment Evidence

- [Formal testing report](evidence/testing/TEST_REPORT.md)
- [Application screenshots](evidence/screenshots/)
- [Database migration](supabase/migrations/20261123_add_reservation_phone.sql)

## Known Limitations

- Email verification redirects to localhost after confirmation.
- Login with the newly registered test account remains unresolved.
- Invalid email formats receive a generic error message.
- Phone number validation checks format rather than ownership.
- Customer name is validated but not separately stored in reservations.
- Older booking functions remain available for compatibility.
- Backend configuration is required for cloud-dependent features.
- Cross-account security and concurrent booking tests remain outstanding.
- Accessibility, performance and usability require further evaluation.
- The application is an educational prototype, not a production service.

## Team Collaboration

This project is maintained in GitHub to support version control, collaboration and traceability.

Team members should contribute through their own GitHub accounts, with meaningful commits documenting their individual work.

Development evidence, requirements, UML diagrams, testing results and project reflections will be documented as part of the university assessment.

## Academic Context

MER PLATES was developed for a university Software Engineering group project.

The project demonstrates practical application of requirements analysis, software design, implementation, testing, version control and professional software engineering practices.

## Project Status

**Android prototype developed — planned manual regression testing completed; final assessment documentation and presentation preparation ongoing.**

## Licence

Developed for educational purposes. No open-source licence has been specified.
