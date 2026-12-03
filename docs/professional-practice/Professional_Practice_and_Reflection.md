# MER PLATES - Professional Practice and Reflection

**Author:** Erika Shrestha
**Issue:** #33
**Project:** MER PLATES Restaurant Reservation Application

## 1. Individual Responsibilities and Contributions

My primary responsibility within the MER PLATES project was technical evaluation, independent testing, database security assessment and professional practice. I worked alongside the development team to identify functional issues, evaluate application reliability and document evidence supporting the quality of the system. My contribution focused on ensuring that the application was not only functional but also secure, accessible and suitable for its intended users.

## 2. Technical Evaluation and Problem-Solving

During development, I investigated authentication issues involving email verification, new-account login and invalid email validation. Working with Supabase helped me understand the relationship between authentication services, email delivery and application functionality (Supabase, n.d.a). Troubleshooting SMTP configuration was particularly challenging, but it improved my ability to investigate technical problems systematically (Supabase, n.d.e).

I conducted independent functional testing covering authentication, restaurant discovery, search, reservations, cancellation, profile management and logout. Initial testing identified limitations in menu navigation and reservation functionality. Subsequent regression testing demonstrated successful menu access, reservation creation and cancellation. However, I recognised that successful individual tests do not guarantee complete system reliability (ISTQB, 2024).

## 3. Security, Usability and Accessibility

An important aspect of my contribution was evaluating database security through Supabase Row Level Security policies (Supabase, n.d.d). I examined ownership-based access restrictions and conducted cross-user testing using authorised test accounts. The results supported reservation data isolation within the tested scenarios.

Nevertheless, missing profile records and broad database privileges highlighted areas requiring further investigation. This strengthened my understanding of least privilege, access control and responsible security testing (Supabase, n.d.c).

I also evaluated usability and accessibility through manual testing. Although the application provided understandable navigation and validation feedback, inconsistent icons, missing visible keyboard focus and historical restaurant identifiers affected the user experience. These findings demonstrated the importance of considering accessibility throughout software development rather than treating it as a final requirement (W3C, 2024).

## 4. Professional Practice and Teamwork

Throughout the project, I used Git and GitHub to organise my individual contributions through separate branches, meaningful commits and pull requests. This approach supported collaboration, accountability and traceability while reducing interference with other team members' work (GitHub, n.d.).

I communicated technical findings and limitations to the project lead and avoided making uncoordinated database changes. The evaluation produced 65 screenshot evidence entries, supported by structured reports, evidence indexes and a defect register. Some screenshots were reused across evaluations, so this figure does not represent unique test cases.

Maintaining accurate documentation was particularly important because unresolved issues needed to remain visible rather than being presented as completed fixes.

## 5. Personal Reflection and Future Development

This project improved my confidence in software testing, database security, technical documentation and collaborative development. Initially, I found authentication troubleshooting and database policy evaluation challenging. Through practical investigation, I developed a more structured approach to identifying problems and evaluating evidence.

If I were to undertake a similar project again, I would introduce automated regression testing earlier, establish clearer acceptance criteria and use dedicated accessibility testing tools. I would also prioritise verification of session termination and database permissions.

Overall, MER PLATES strengthened my understanding of responsible software engineering and demonstrated how technical competence, communication, ethical decision-making and continuous improvement contribute to reliable software development.

## References

The complete Harvard reference list is available in the [Harvard References and Bibliography](Harvard_References.md).
