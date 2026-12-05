# Study Log

A daily record of what I study on my way to a QA role.

## 2026-11-30
- **Hours:** 1
- **Done:** created the qa-portfolio repository and added the README.
- **Learned:** basic Git workflow (init, add, commit, remote, push).
- **Questions:** none yet.

## 2026-11-30 (evening)
- **Hours:** 1
- **Done:** wrote the QA, QC and testing definitions in my own words and added them to notes/glossary.md.
- **Learned:** QA is about the process and prevents defects, QC checks the final product, and testing is a part of QC.
- **Next:** SDLC and STLC, then severity vs priority.

## 2026-11-30 (night)
- **Hours:** 1
- **Done:** studied SDLC, STLC, Waterfall and Agile/Scrum and added notes/lifecycle.md.
- **Learned:** STLC is a part of SDLC, Waterfall is sequential with testing at the end, Agile and Scrum work in sprints with testing in every sprint.
- **Next:** severity vs priority, then test design techniques.

## 2026-11-30 (late night)
- **Hours:** 1
- **Done:** studied functional and non-functional testing, smoke, sanity, regression, retest and exploratory testing, and added notes/test-types.md.
- **Learned:** retest checks one fixed bug while regression checks the rest of the product, and smoke is wide and shallow while sanity is narrow.
- **Next:** severity vs priority, then test design techniques.

## 2026-11-30 (defects)
- **Hours:** 1
- **Done:** studied the bug life cycle, severity and priority, and added notes/defects.md.
- **Learned:** severity is the technical impact of a bug and priority is how urgent the fix is for the business, so they can be different.
- **Next:** test design techniques (equivalence partitioning and boundary value analysis).

## 2026-12-05 (test cases)
- **Time:** 2 h
- **Done:** wrote 8 test cases for the Sauce Demo login page in Excel.
- **Learned:** the fields of a good test case (ID, title, preconditions, steps, test data, expected result, priority, actual result, status), how to choose priority, and that status is Pass, Fail or Blocked, not Positive or Negative.
- **Next:** review the test cases, move them to Markdown and try TestRail.

## 2026-12-05 (test case review)
- **Time:** 45 min
- **Done:** reviewed and improved my 8 login test cases.
- **Changed:** merged 8 sheets into one table with one row per test case, fixed typos, replaced Login with Username to match the UI, made empty-field steps explicit, moved the login into the steps of the logout test, wrote expected results in present tense, added a Type column and adjusted priorities.
- **Learned:** a test case should be clear enough for another person to run it without questions, and repeating test cases with different data are good candidates for automation.
- **Next:** convert the table to Markdown and try TestRail.
