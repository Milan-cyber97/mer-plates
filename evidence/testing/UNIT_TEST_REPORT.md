# MER PLATES - Automated Unit Testing

Date: 27 November 2026

## Methodology

Python unittest and unittest.mock were used to test
the existing cloud.py backend logic without connecting
to the live Supabase database.

## Results

- Total automated tests: 15
- Passed: 15
- Failed: 0
- Errors: 0
- Pass rate: 100%
- Execution time: 0.034 seconds

## Test Coverage

- Authentication and session management
- Password validation
- Profile validation and upsert requests
- Restaurant ID validation
- Table availability requests
- Reservation phone number payload
- Reservation cancellation requests
- Unauthenticated request rejection
- JSON response handling
- HTTP and network error handling

## Reproduction

python3 -m unittest discover -s tests -v

## Limitations

These tests use mocked backend responses. They do not
verify live database transactions, RLS enforcement,
Android UI behaviour or concurrent reservations.

The existing manual integration scripts remain separate
because they require credentials and live database access.
