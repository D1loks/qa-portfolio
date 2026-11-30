# Types of Testing

## Functional vs non-functional
- Functional testing checks what the system does, for example that a user can log in with a correct password.
- Non-functional testing checks how the system does it: speed, security, usability and compatibility.

## Smoke
A quick check of the most important functions after a new build to see whether the build is stable enough for further testing.

## Sanity
A narrow check of one specific change or fix to make sure it works and did not break anything obvious nearby.

## Regression
Checking that new changes did not break the features that worked before. Often automated.

## Retest
Repeating the same steps to confirm that a specific fixed bug is really gone.

## Exploratory
Testing without ready test cases: the tester explores the product and invents scenarios using experience and curiosity.

## Easy to confuse
- Retest checks the fixed bug, regression checks the rest of the product.
- Smoke is wide and shallow, sanity is narrow and deeper.
