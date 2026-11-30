# Defects: Life Cycle, Severity and Priority

## Defect
A difference between how the product should work according to the requirements and how it actually works. It is described in a bug report so that a developer can reproduce and fix it.

## Bug life cycle
1. New: the tester found the defect and created a bug report.
2. Assigned / Open: the bug is accepted and assigned to a developer.
3. In Progress: the developer is fixing it.
4. Fixed: the developer believes the bug is fixed.
5. Ready for Retest: the fix is passed to the tester.
6. Retest: the tester repeats the steps. If the bug is gone it becomes Verified and then Closed, if not it is Reopened.

Other statuses: Rejected (not a bug), Duplicate, Deferred (postponed to a later release), Cannot Reproduce.

## Severity vs priority
- Severity is how strongly the defect affects the system. It is a technical assessment, usually set by the tester.
- Priority is how soon the defect must be fixed. It is a business decision.

### Examples
- High severity, high priority: customers cannot pay for an order on the website.
- High severity, low priority: the app crashes only in an outdated browser used by almost nobody.
- Low severity, high priority: a typo in the company name on the home page before an investor presentation.
- Low severity, low priority: a button is shifted by 2 pixels on a rarely visited page.
