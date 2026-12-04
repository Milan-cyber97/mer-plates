# Final Security and Regression Testing

## 1. Test Information

- Project: MER PLATES
- Date: 4 December 2026
- Tester: Milan (Technical Lead)
- Source commit: 376521b
- Security fix: Pull Request #52
- Device: Redmi 12, Android 15
- Application version: 0.1

## 2. Database Security Hardening

The following changes were applied and verified in Supabase:

- Row Level Security enabled on all nine application tables.
- TRUNCATE, TRIGGER and REFERENCES privileges revoked
  from anon and authenticated roles across nine tables.
- All 54 targeted effective privilege combinations
  verified as disabled.
- Overly permissive restaurant table SELECT policy removed.
- Redundant menu SELECT policy removed.
- Existing active-table filtering policy retained.

The changes are recorded in:
supabase/migrations/20261204_security_hardening.sql

## 3. Cross-Account Privacy Defect

During account-switching tests, booking form information
from a previous customer remained visible after logout.

The application was updated to:

- Clear customer-specific booking information.
- Reset date, time, guest count and table selection.
- Clear cached reservation and profile information.
- Clear authentication form fields.
- Invalidate outdated reservation and table-loading callbacks.
- Introduce a thread-safe guard for tracked background requests.

The original privacy defect passed subsequent desktop
and Android regression testing.

## 4. Final Testing Results

| Test category | Total | Passed | Failed | Inconclusive |
|---|---:|---:|---:|---:|
| Automated unit tests | 27 | 27 | 0 | 0 |
| Desktop regression | 23 | 23 | 0 | 0 |
| Android authentication | 8 | 8 | 0 | 0 |
| Android core functionality | 11 | 11 | 0 | 0 |
| Android security regression | 13 | 12 | 0 | 1 |

Final Android result: 31 of 32 checks passed (96.88%).

## 5. Android Security Test Details

| ID | Test | Result |
|---|---|---|
| SEC-01 | Repeated authentication attempts blocked | Pass |
| SEC-02 | Logout blocked during pending request | Inconclusive |
| SEC-03 | Logout succeeds after requests finish | Pass |
| SEC-04 | Login credentials cleared | Pass |
| SEC-05 | Account B login without application restart | Pass |
| SEC-06 | Previous customer name and phone cleared | Pass |
| SEC-07 | Booking date, time and guests reset | Pass |
| SEC-08 | Previous table selection cleared | Pass |
| SEC-09 | Previous account reservations hidden | Pass |
| SEC-10 | Previous account profile information hidden | Pass |
| SEC-11 | Second account creates separate reservation | Pass |
| SEC-12 | Protected screens inaccessible after logout | Pass |
| SEC-13 | Android back navigation works correctly | Pass |

SEC-02 could not be conclusively observed on Android
because the background request completed too quickly.
Related automated and desktop checks passed.

## 6. Final APK Verification

- Filename: MER_PLATES_v0.1.apk
- Size: 35,441,757 bytes
- Package: org.merplates.merplates
- Version: 0.1
- Version code: 10241
- Minimum SDK: 24
- Target SDK: 33
- Compile SDK: 33
- Architecture: arm64-v8a
- Declared permission: INTERNET
- Android backup: Disabled
- Build type: Debug

SHA-256:

237e065393899b2c6c74ac0ab0c0f2573b3cf1e9ddbae7c7a3970d41a2eeb483

The build, transferred APK and final submission copy
returned matching SHA-256 checksums.

APK archive integrity and manifest checks passed.
The previous working APK was retained as a verified backup.

## 7. Repository Security

- Repository visibility restored to private.
- Git history scanned using Gitleaks.
- One finding identified as a Supabase publishable client key.
- No privileged credential was identified by that scan.

The scan does not establish that all repository content
is free from sensitive information.

## 8. Limitations

- Android manual testing was performed on one physical device.
- Results are based on developer-reported manual observations.
- Automated tests include mocked dependencies.
- Direct API account isolation and RPC security require
  additional independent verification.
- Comprehensive penetration, performance and accessibility
  testing have not been established.
- The APK is an academic demonstration debug build,
  not a production release.
- Pre-merge peer approval for PR #52 has not been verified.

## 9. Conclusion

The final build passed the core functional regression
checks and the cross-account privacy regression checks.

The database hardening and session-state improvements
provide stronger protection for customer information.

The application is ready for academic demonstration
within the documented testing scope and limitations.
