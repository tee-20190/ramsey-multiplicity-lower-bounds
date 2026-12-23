# Verification

| folder | supports | README |
|---|---|---|
| `asymptotic` | Theorem 1.1, through the certificate in Section 6 | [data and programs](asymptotic/README.md) |
| `comparison` | the enclosure of Conlon's constant | [programs](comparison/README.md) |
| `finite` | Theorem 1.2, orders seven to ten, with the flag algebra inequalities | [data, programs, controls](finite/README.md) |
| `obstruction` | the numbers in Section 13 | [programs](obstruction/README.md) |
| `sphere` | the constant in the appendix | [programs](sphere/README.md) |

`checks.json` is the list that `../verify_all.py` reads. Each entry has the LaTeX label of the statement that uses the result, the command, a measured time in seconds and
the expected last line. To run one program directly, go to its folder and use, for example, `python -E -s -S -B verify_seven.py`.
A program ends with one line that starts with `PASS`. If a test fails, it stops with an error and a nonzero exit code.

What has to be trusted: the proofs in the paper that reduce the theorems to these computations, the statements that the programs test, and the correctness of
Python. The data come from numerical searches. They need not be trusted, because the programs test every condition on them.
