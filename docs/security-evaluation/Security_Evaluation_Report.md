\# MER PLATES – Database Security and RLS Evaluation



\*\*Author:\*\* Erika Shrestha  

\*\*Date:\*\* 1 December 2026  

\*\*GitHub Issue:\*\* #30  

\*\*Project:\*\* MER PLATES



\## 1. Introduction



The purpose of this evaluation was to independently assess the database security of MER PLATES, focusing on authentication, database permissions and Row Level Security (RLS). The evaluation aimed to determine whether authenticated users could access their own private reservations and profiles without accessing information belonging to other users.



\## 2. Testing Methodology



Testing was conducted using the MER PLATES desktop application and Supabase SQL Editor. Two authorised user accounts were used to examine authentication and data isolation. Read-only SQL queries were executed to inspect database permissions, verify RLS configurations and simulate authenticated database sessions.



No production records or security policies were modified during the evaluation.



\## 3. Row Level Security Evaluation



RLS was confirmed to be enabled on both the reservations and profiles tables.



The following six policies were reviewed:



\- Users can view own reservations.

\- Users can create own reservations.

\- Users can cancel own reservations.

\- Users can read own profile.

\- Users can create own profile.

\- Users can update own profile.



Each policy contained an ownership-based condition using the authenticated user's ID. These conditions are designed to prevent users from accessing or modifying records belonging to other accounts.



\## 4. Security Testing Results



| Test | Actual result | Status |

|---|---|---|

| Login using two authorised accounts | Both accounts logged in successfully | Pass |

| Reservations RLS enabled | True | Pass |

| Profiles RLS enabled | True | Pass |

| Anonymous SELECT permission | False for both tables | Pass |

| User A accessing own reservations | Five reservations returned | Pass |

| User B accessing User A's reservations | Zero reservations returned | Pass |

| User A accessing own profile | One profile returned | Pass |

| User B accessing User A's profile | Zero profiles returned | Pass |

| User B accessing own profile | Zero profiles returned | Defect identified |

| Least privilege permissions | Excessive privileges detected | Fail |



\## 5. Identified Security and Functional Issues



\### 5.1 Excessive Database Permissions



Both anonymous and authenticated database roles were found to have TRUNCATE permissions on the reservations and profiles tables.



This represents a potential security risk because TRUNCATE can remove all records from a table and is not restricted by RLS policies. Other potentially unnecessary permissions, including REFERENCES and TRIGGER, were also observed.



\*\*Recommendation:\*\* The technical lead should review the existing privileges and remove unnecessary permissions following the principle of least privilege. Application compatibility should be verified before implementing changes.



\### 5.2 Missing User Profiles



Further investigation revealed that three out of four registered authentication accounts did not have corresponding profile records.



\- Total registered users: 4

\- Users with profiles: 1

\- Users without profiles: 3

\- Percentage of missing profiles: 75%



No automatic profile creation trigger was found on the authentication users table during the inspection. However, the application may handle profile creation separately.



\*\*Recommendation:\*\* Investigate the registration and profile creation process to ensure that every account requiring a profile receives one successfully.



\## 6. Professional Practice



Throughout the evaluation, I used authorised accounts and avoided destructive testing. I collected screenshots and SQL results to support my findings. Potential security weaknesses were documented for coordination with the technical lead rather than making unauthorised changes to the shared production database.



This approach helped maintain data integrity while allowing me to independently evaluate the system.



\## 7. Testing Limitations



The evaluation focused on read-only database access and policy inspection. INSERT, UPDATE, DELETE and TRUNCATE operations were not functionally tested against production records.



The authenticated SQL tests used simulated database identities rather than direct application API requests. Therefore, complete end-to-end API security and the exploitability of excessive permissions were not established.



The underlying cause of missing profiles also requires further investigation.



\## 8. Conclusion



The evaluation found that the ownership-based RLS policies provided effective read-access isolation in the completed tests. Anonymous users were restricted from reading private reservation and profile information.



However, excessive database permissions and missing profile records require further investigation and remediation. Addressing these findings would improve database security, reliability and consistency.



\## 9. Evidence



Supporting screenshots and SQL testing results are to be stored in the accompanying evidence directory.



\## 10. References



\- Supabase – Row Level Security: https://supabase.com/docs/guides/database/postgres/row-level-security

\- PostgreSQL – Row Security Policies: https://www.postgresql.org/docs/current/ddl-rowsecurity.html

\- PostgreSQL – Privileges: https://www.postgresql.org/docs/current/ddl-priv.html

\- OWASP – Authorization Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Authorization\_Cheat\_Sheet.html

