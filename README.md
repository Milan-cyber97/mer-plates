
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

## Testing

Development testing includes:

- Python syntax validation.
- Android APK compilation.
- Installation and launch on a physical Android device.
- Manual inspection of screen layouts.
- Verification of profile editing and password-change popup layouts.

Further end-to-end testing should cover registration, login, reservation creation, cancellation, error handling and backend data consistency.

## Known Limitations

- Full end-to-end test coverage is not yet documented.
- Backend configuration is required for cloud-dependent features.
- The application is currently a university project prototype rather than a production restaurant booking service.
- Accessibility, security and usability require further evaluation.

## Team Collaboration

This project is maintained in GitHub to support version control, collaboration and traceability.

Team members should contribute through their own GitHub accounts, with meaningful commits documenting their individual work.

Development evidence, requirements, UML diagrams, testing results and project reflections will be documented as part of the university assessment.

## Academic Context

MER PLATES was developed for a university Software Engineering group project.

The project demonstrates practical application of requirements analysis, software design, implementation, testing, version control and professional software engineering practices.

## Project Status

**Android prototype developed — testing and assessment documentation ongoing.**

## Licence

Developed for educational purposes. No open-source licence has been specified.
