# Final Android Regression and Packaging Verification

## Test environment

- Date: 4 December 2026
- Application: MER PLATES v0.1
- Device: Redmi 12 (23053RN02A)
- Operating system: Android 15
- Base commit: 69d44ea
- Branch: fix/final-android-packaging
- Architecture: arm64-v8a
- Build type: Debug APK
- Method: Manual physical-device regression

## Packaging verification

| Check | Result |
|---|---|
| Android build | PASS |
| Original APK size | 66,531,149 bytes |
| Optimised APK size | 35,439,533 bytes |
| Size reduction | 46.73% |
| Internal archive inspection | PASS |
| Internal archive entries | 28 |
| Development file exclusion check | PASS |
| Application assets retained | PASS |
| Android allowBackup | false |
| SHA-256 integrity | PASS |
| Physical device installation | PASS |

### Final APK SHA-256

309f9ec470d10483454b1ad027e5bc9f52a83f2a5ec80eb57743dfae60fe0027

## Functional regression results

| ID | Test scenario | Result |
|---|---|---|
| AR01 | Application launches without crashing | PASS |
| AR02 | Existing account login | PASS |
| AR03 | Invalid login email rejected | PASS |
| AR04 | Invalid registration email rejected | PASS |
| AR05 | New account registration | PASS |
| AR06 | Verification email received | PASS |
| AR07 | Email confirmation link works | PASS |
| AR08 | New account login and profile creation | PASS |
| AR09 | Restaurant browsing and images displayed | PASS |
| AR10 | Restaurant menu displayed | PASS |
| AR11 | Successful table reservation | PASS |
| AR12 | Past date and time rejected | PASS |
| AR13 | Table capacity validation | PASS |
| AR14 | Conflicting reservation prevented | PASS |
| AR15 | Reservation details displayed | PASS |
| AR16 | Reservation cancellation | PASS |
| AR17 | Cancelled table becomes available | PASS |
| AR18 | Profile update saved | PASS |
| AR19 | Logout and protected screen access | PASS |
| AR20 | Android back button navigation | PASS |

## Summary

- Total tests: 20
- Passed: 20
- Failed: 0
- Reported pass rate: 100%

Packaging optimisation reduced the APK size by
approximately 46.73% without changing application code.

Inspection of the internal application archive found
no matching excluded development directories or test scripts.

Android standard application-data backup was disabled
and verified in the packaged Android manifest.

## Limitations

Functional results are based on manual tester confirmations
on one physical Android device.

Comprehensive security testing, simultaneous booking
concurrency, performance benchmarking and additional
Android device compatibility remain unverified.

The debug APK is intended for academic assessment
and demonstration, not production distribution.
