\# MER PLATES – Security Evaluation Evidence Index



\*\*Author:\*\* Erika Shrestha  

\*\*Date:\*\* 1 December 2026  

\*\*GitHub Issue:\*\* #30  

\*\*Total evidence screenshots:\*\* 25



\## 1. Row-Level Security Policy Inspection



| Evidence | Description |

|---|---|

| \[01](evidence/01\_Reservations\_RLS\_Policies.png) | Reservation RLS policy overview |

| \[02](evidence/02\_Reservations\_SELECT\_Policy.png) | Reservation SELECT ownership condition |

| \[03](evidence/03\_Reservations\_INSERT\_Policy.png) | Reservation INSERT ownership condition |

| \[04](evidence/04\_Reservations\_DELETE\_Policy.png) | Reservation DELETE ownership condition |

| \[05](evidence/05\_Profiles\_RLS\_Policies.png) | Profile RLS policy overview |

| \[06](evidence/06\_Profiles\_SELECT\_Policy.png) | Profile SELECT ownership condition |

| \[07](evidence/07\_Profiles\_INSERT\_Policy.png) | Profile INSERT ownership condition |

| \[08](evidence/08\_Profiles\_UPDATE\_Policy.png) | Profile UPDATE ownership conditions |



\## 2. Database Permissions and Configuration



| Evidence | Description |

|---|---|

| \[09](evidence/09\_Database\_Permissions\_Complete.png) | Complete database privilege inspection |

| \[10](evidence/10\_Reservations\_SQL\_Policy\_Verification.png) | SQL verification of reservation policies |

| \[11](evidence/11\_Reservations\_INSERT\_With\_Check\_Verification.png) | INSERT WITH CHECK condition verification |

| \[12](evidence/12\_Effective\_Database\_Permissions.png) | Effective SELECT and TRUNCATE permissions |

| \[13](evidence/13\_RLS\_Configuration\_Verification.png) | Confirmation that RLS is enabled on both tables |



\## 3. Independent Application Testing



| Evidence | Description |

|---|---|

| \[14](evidence/14\_User\_A\_Profile.png) | User A application profile |

| \[15](evidence/15\_User\_B\_Profile.png) | User B application profile |

| \[16](evidence/16\_User\_A\_Booking\_History.png) | User A booking history containing five past reservations |

| \[17](evidence/17\_User\_B\_Empty\_Booking\_History.png) | User B empty booking history |



\## 4. Authenticated Database Access Testing



| Evidence | Description |

|---|---|

| \[18](evidence/18\_Cross\_User\_Reservation\_Access\_Test.png) | Initial cross-user reservation access test |

| \[19](evidence/19\_Owner\_Reservation\_Access\_Test.png) | Owner access to five reservations |

| \[20](evidence/20\_Cross\_User\_Profile\_Access\_Test.png) | Cross-user profile read restriction |

| \[21](evidence/21\_Owner\_Profile\_Access\_Test.png) | Successful owner profile access |

| \[22](evidence/22\_User\_B\_Profile\_Isolation\_Test.png) | User B profile isolation and missing profile observation |



\## 5. Defect Investigation and Final Verification



| Evidence | Description |

|---|---|

| \[23](evidence/23\_Profile\_Creation\_Trigger\_Check.png) | No visible profile creation triggers returned |

| \[24](evidence/24\_Missing\_Profile\_Verification.png) | Three out of four registered users missing profile records |

| \[25](evidence/25\_Final\_Reservation\_Isolation\_Test.png) | Final authenticated reservation isolation verification |



\## 6. Summary of Findings



\- RLS is enabled on both evaluated tables.

\- All six ownership-based RLS policies were inspected.

\- Completed read-access tests support account isolation.

\- Anonymous SELECT permissions are restricted.

\- Excessive TRUNCATE privileges were identified.

\- Three registered users have missing profile records.

\- No production records or database security policies were modified during testing.



\## 7. Testing Limitations



The evaluation focused on read-only SQL testing and security policy inspection. Write operations were not functionally tested. Full API security and the exploitability of excessive database privileges were not established.



The identified defects require further investigation and coordination with the technical lead.

