# Study Log

A daily record of what I study on my way to a QA role.

## 2026-11-30

* **Hours:** 1
* **Done:** created the qa-portfolio repository and added the README.
* **Learned:** basic Git workflow (init, add, commit, remote, push).
* **Questions:** none yet.

## 2026-11-30 (evening)

* **Hours:** 1
* **Done:** wrote the QA, QC and testing definitions in my own words and added them to notes/glossary.md.
* **Learned:** QA is about the process and prevents defects, QC checks the final product, and testing is a part of QC.
* **Next:** SDLC and STLC, then severity vs priority.

## 2026-11-30 (night)

* **Hours:** 1
* **Done:** studied SDLC, STLC, Waterfall and Agile/Scrum and added notes/lifecycle.md.
* **Learned:** STLC is a part of SDLC, Waterfall is sequential with testing at the end, Agile and Scrum work in sprints with testing in every sprint.
* **Next:** severity vs priority, then test design techniques.

## 2026-11-30 (late night)

* **Hours:** 1
* **Done:** studied functional and non-functional testing, smoke, sanity, regression, retest and exploratory testing, and added notes/test-types.md.
* **Learned:** retest checks one fixed bug while regression checks the rest of the product, and smoke is wide and shallow while sanity is narrow.
* **Next:** severity vs priority, then test design techniques.

## 2026-11-30 (defects)

* **Hours:** 1
* **Done:** studied the bug life cycle, severity and priority, and added notes/defects.md.
* **Learned:** severity is the technical impact of a bug and priority is how urgent the fix is for the business, so they can be different.
* **Next:** test design techniques (equivalence partitioning and boundary value analysis).

## 2026-12-05 (test cases)

* **Time:** 2 h
* **Done:** wrote 8 test cases for the Sauce Demo login page in Excel.
* **Learned:** the fields of a good test case (ID, title, preconditions, steps, test data, expected result, priority, actual result, status), how to choose priority, and that status is Pass, Fail or Blocked, not Positive or Negative.
* **Next:** review the test cases, move them to Markdown and try TestRail.

## 2026-12-05 (test case review)

* **Time:** 45 min
* **Done:** reviewed and improved my 8 login test cases.
* **Changed:** merged 8 sheets into one table with one row per test case, fixed typos, replaced Login with Username to match the UI, made empty-field steps explicit, moved the login into the steps of the logout test, wrote expected results in present tense, added a Type column and adjusted priorities.
* **Learned:** a test case should be clear enough for another person to run it without questions, and repeating test cases with different data are good candidates for automation.
* **Next:** convert the table to Markdown and try TestRail.



## 2026-12-09 (test automation)

* **Time:** 45 min
* **Done:** automated my 8 Sauce Demo login test cases in Python with Playwright and pytest, and added them to saucedemo-playwright-python/test\_cases\_auto.py.
* **Learned:** how to find elements with locators (data-test selectors, get\_by\_test\_id) and act on them with fill and click, how to check results with expect (to\_be\_visible, to\_have\_text, to\_have\_url), and how to wait for an element with auto-wait, expect or wait\_for instead of time.sleep.
* **Fixed:** pytest ran 7 of 8 tests because one function name did not start with test\_. I renamed it, and pytest --collect-only -q shows which tests get collected.
* **Next:** add a README table that maps each manual test case to its automated test, convert the test cases to Markdown and try TestRail.

## 2026-12-09 (test case update)

* **Time:** 4.5 h
* **Done:** improved my Sauce Demo test cases, ran every new test case manually and recorded the results. The table now has 61 test cases in 4 modules (Login, Inventory, Cart, Checkout): 47 Pass and 14 Fail.
* **Changed:** removed a duplicate test case and empty rows, fixed typos and the cart/card mistake, wrote expected results in present tense and made preconditions one style, added the Module, Severity and Bug ID columns, dropdown lists for Module, Priority, Type, Status and Severity, a filter, a frozen header and colours for Pass and Fail, gave the test cases IDs with module prefixes (LOGIN, INV, CART, CHK), and renamed the file to saucedemo-test-cases.xlsx because it covers more than login.
* **Added:** a Summary sheet with formulas that count test cases by module and status and failed test cases by severity, and 37 new test cases: more login checks (Enter key, letter case, spaces, SQL injection and a script tag in the username, masked password, direct URL without login, Back button after logout, session after refresh, error\_user, visual\_user and performance\_glitch\_user), the same inventory, cart and checkout checks for standard\_user, and checkout validation.
* **Found:** sorting, cart, product details and checkout fail for problem\_user and error\_user but pass for standard\_user, so those bugs belong to the accounts. Checkout can also be completed with an empty cart (total $0.00).
* **Learned:** a bug found with problem\_user needs a baseline test with standard\_user, and a Fail should be double-checked before it is recorded: my Fail for the password field was a mistake, because DevTools shows type="password" and the characters are hidden.
* **Next:** add more automated test cases for the new rows in the table, then the README table that maps manual to automated test cases, Markdown and TestRail.

## 2026-12-10 (login test automation)

* **Time:** 1 h
* **Done:** automated all 27 Sauce Demo login test cases (LOGIN-001 to LOGIN-027) with Playwright and pytest. All 27 tests pass.
* **Changed:** split the project into a tests folder with test\_login.py, added conftest.py with a login\_as fixture so the tests do not repeat the login steps, added pytest.ini and .gitignore, named the tests by test case ID, and grouped test cases with the same steps and different data into one test with pytest.mark.parametrize.
* **Learned:** how to share steps between tests with a fixture, how parametrize runs one test with several data sets, how to check that no alert appears with page.on("dialog"), and that expect waits 5 seconds by default, so a slow page needs a bigger timeout.
* **Found:** for performance\_glitch\_user the page address changes at once but the product list appears after about 5 seconds, so the test waits for the product list.
* **Fixed:** pytest failed with "fixture 'page' not found" because pytest-playwright was not installed for the Python that PyCharm uses. I installed it there.
* **Next:** automate the inventory, cart and checkout test cases in their own files, then the README table that maps manual test cases to automated ones, Markdown and TestRail.
