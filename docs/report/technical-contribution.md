## Development Process and Collaboration

The development of MER PLATES followed an iterative Agile approach, with implementation divided into manageable tasks covering application development, backend integration, testing and documentation. During later development, GitHub Issues, Kanban tracking and sprint planning supported task allocation, progress monitoring and individual accountability. My primary responsibility was the technical implementation of the Android application and its integration with the Supabase backend (MER PLATES Development Team, 2026a).

The application was developed using Python and the Kivy framework to provide an interactive restaurant reservation interface. The initial implementation was recorded in commit `7be37cd`, followed by substantial improvements to restaurant discovery, booking functionality and backend integration in commit `9758c57`. Supabase supported authentication, profile management and persistent reservation data, enabling the application to communicate with a centralised database rather than relying exclusively on local storage.

Development involved identifying and resolving technical problems through iterative improvements. A duplicate key error affecting profile updates was addressed in commit `a62688c` through changes to the profile upsert functionality. Reservation phone number validation was subsequently implemented in commit `efd6b3d`, with the associated database migration documented in commit `c51db62`. These improvements strengthened data consistency and reduced invalid user submissions.

Collaboration was organised through separate development branches, pull requests and peer reviews. As technical lead, I reviewed the requirements and system design documentation submitted through pull request #41. Two formal reviews requested corrections concerning functional requirements, traceability, testing evidence and UML diagram accuracy. Following the revisions, I approved the contribution after reviewing the updated documentation and successful continuous integration check. This process demonstrated constructive collaboration and quality assurance before integration into the main branch.

Automated continuous integration was configured using GitHub Actions in commit `c9c3bf3`, supporting repeatable execution of Python unit tests. Although the repository's GitHub plan restricted branch protection functionality, this limitation was documented in the collaboration policy, and a manual peer review process was established instead (MER PLATES Development Team, 2026b).

The development process also emphasised maintainability and reproducibility through README documentation, database migration records and Android screenshot evidence. These artefacts supported communication between team members and provided evidence of implementation progress.

Overall, the iterative development approach enabled technical improvements to be introduced progressively while maintaining a documented contribution history. However, reliance on manual review rather than enforced branch protection introduced a governance limitation. Future development should incorporate stronger automated merge controls, clearer integration requirements and earlier coordination of authentication and database changes to reduce integration risks.

Formal Kanban tracking was introduced later in development. The retrospective [risk and change register](../../evidence/planning/RISK_AND_CHANGE_REGISTER.md) records mitigation measures, implementation changes and unresolved risks, supporting transparent evaluation of the development process.

## Testing and Product Evaluation

Testing was conducted through manual functional testing, Android regression testing and automated Python unit testing. The objective was to evaluate whether MER PLATES satisfied its principal functional requirements while identifying technical limitations that could affect reliability, security and user experience.

The manual testing report recorded 22 checks, comprising 20 full passes, one pass with a known issue and one partial pass. This produced a full pass rate of 90.9%. Testing evidence was documented through commits `c803a3a` and `5053bca`, providing a record of functional behaviour and subsequent regression testing (MER PLATES Development Team, 2026c).

Five final regression tests were successfully completed on a Redmi 12 Android device. These verified rejection of past booking dates and times, appropriate table capacity selection, prevention of reservations for already booked tables and restoration of table availability following cancellation. These results demonstrated that important reservation rules operated correctly within the recorded test scenarios.

Automated backend testing was introduced in commit `fe3bb85` using Python's unittest and unittest.mock modules. All 15 automated tests passed, achieving a 100% pass rate with a recorded execution time of 0.034 seconds. Coverage included authentication, session management, profile validation, reservation requests, phone number payloads, cancellation, unauthenticated request rejection and network error handling (MER PLATES Development Team, 2026d).

Mocked responses enabled repeatable testing without requiring live database credentials. Integration with GitHub Actions supported automated verification during collaborative development. However, successful mocked tests did not establish that live database transactions, Android interface behaviour, row-level security enforcement or simultaneous reservation requests operated correctly under real-world conditions.

Independent evaluation also identified concerns relating to authentication, profile creation, navigation reliability, accessibility and database permissions. Although authentication improvements were proposed through pull request #42, this contribution remained unmerged at the time of evaluation. Consequently, email verification and newly registered account login could not be considered fully resolved.

The product demonstrated successful implementation of its principal restaurant discovery and reservation functionality within the recorded testing conditions. Nevertheless, the reported results should not be interpreted as evidence of complete production readiness. In particular, simultaneous booking requests and comprehensive cross-account security enforcement required further independent verification.

Future improvements should prioritise live authentication regression testing, concurrent reservation testing, database permission restrictions and accessibility enhancements. Additional testing across different Android devices and screen sizes would strengthen confidence in application compatibility.

Overall, the combination of manual testing, automated unit testing and independent evaluation provided meaningful evidence of functional achievement while exposing areas requiring further development. The evaluation demonstrates a working application with documented limitations rather than a fully validated production system.

### Representative Regression Test Results

| Test ID | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC18 | Past date validation | Reject past date | Past date rejected with validation message | Pass |
| TC19 | Past time validation | Reject past time | Please choose a future time | Pass |
| TC20 | Table capacity validation | Enforce suitable capacity | Only suitable tables for six or eight guests selectable | Pass |
| TC21 | Booked table prevention | Prevent duplicate booking | Previously booked table blocked; alternative table available | Pass |
| TC22 | Cancellation and table release | Restore availability | Cancelled table becomes available again | Pass |

Source: [Manual Testing Report](../../evidence/testing/TEST_REPORT.md). Tests were recorded on a Redmi 12. Simultaneous booking requests remain unverified.

## Harvard References
MER PLATES Development Team (2026a) *MER PLATES application source code and development history*. Available at: https://github.com/Milan-cyber97/mer-plates (Accessed: 3 December 2026).

MER PLATES Development Team (2026b) *Collaboration policy and branch protection limitations*. Available at: https://github.com/Milan-cyber97/mer-plates/blob/main/evidence/planning/COLLABORATION_POLICY.md (Accessed: 3 December 2026).

MER PLATES Development Team (2026c) *MER PLATES functional testing report*. Available at: https://github.com/Milan-cyber97/mer-plates/blob/main/evidence/testing/TEST_REPORT.md (Accessed: 3 December 2026).

MER PLATES Development Team (2026d) *MER PLATES automated unit testing report*. Available at: https://github.com/Milan-cyber97/mer-plates/blob/main/evidence/testing/UNIT_TEST_REPORT.md (Accessed: 3 December 2026).
