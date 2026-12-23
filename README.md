# Lower bounds for the Ramsey multiplicity of complete graphs

Thomas Shanahan (Independent), ORCID [0009-0002-8914-5603](https://orcid.org/0009-0002-8914-5603)

This repository contains a paper, the certificate data for its computations, and the programs that check them.

- `paper.pdf`: the paper. `paper.md` is a Markdown copy of the same text, and `src/` is the LaTeX source.
- `verification/`: data and programs. Start with [`verification/README.md`](verification/README.md).
- `verify_all.py`: checks the file hashes and runs the programs.

## Results

Let $c_t$ be the limiting minimum proportion of $t$-sets that span a monochromatic clique in a two-colouring of the edges of $K_n$.

1. **Large cliques.** $\limsup_{t\to\infty} (-\log c_t)/t^2 \le \gamma = 763770671970521854168069/10^{24} \lt \log 2.146355$. So $c_t \ge 2.146355^{-t^2}$
   for all sufficiently large $t$. Conlon (2012) proved $c_t \ge C^{-(1+o(1))t^2}$ with a constant $C$ between $2.18058$ and $2.18059$. The proof gives no useful value of $t$
   from which the new bound holds.
2. **Small cliques.**

   | $t$ | bound for $c_t$ | exact value | largest earlier value that we found |
   |---|---|---|---|
   | 7 | $2.25\cdot10^{-8}$ | $2250/10^{11}$ | $2231/10^{11}$ (jamesal1, 17 December 2026, Lean, unrefereed) |
   | 8 | $3.04\cdot10^{-12}$ | $304/10^{14}$ | $1.2317685\cdot10^{-13}$ (Eriksson, with Pinho's bound for $c_6$ as input) |
   | 9 | $7.75\cdot10^{-17}$ | $775/10^{19}$ | none found |
   | 10 | $3.83\cdot10^{-22}$ | $383/10^{24}$ | none found |

   For $t=7$ the improvement is less than one percent.
3. **Limits of the method.** With the cost functions used in the paper, a natural two-sided version of the argument for large $t$ cannot improve Conlon's constant
   as long as it has to pay for every order of the pivot colours and its density thresholds are at most $1/2$. This is a statement about a method of proof. It gives no upper bound for $c_t$.

The bound $c_6 \ge 33123925/10^{12}$ that also occurs in the data is due to Ricardo Pinho. See `THIRD_PARTY_NOTICES.md`.

**Status.** The paper has not been peer reviewed. The programs check only the finite computations. The arguments that reduce the theorems to these computations are in
the paper and are not formalized in a proof assistant.

## Checking the computations

The programs need Python 3.10 or later and nothing else.

```
python verify_all.py            # file hashes and the short checks, about three minutes on one core
python verify_all.py full       # all checks, about 25 minutes on one core
python verify_all.py --list     # list of checks with the statement that each one supports
```

Add `--jobs N` to run several checks at the same time. Every statement with a computation is checked by at least two programs that share the data and the statement
but no code. All decisions compare integers or rational numbers.

The file `verification/finite/flags/flags8.json` has 42 MB.

## AI assistance

The constructions, proofs, programs and text were developed with substantial assistance from AI systems (GPT-6.3 Astra Pro, Claude Opus 5.6, and Gemini through
Antigravity) under the direction and review of Thomas Shanahan. Separate AI sessions examined every theorem for errors, ran the programs again from a clean copy and
wrote further checking programs from the statements. This does not replace refereeing by mathematicians.

## Licence

| Material | Terms | File |
|---|---|---|
| Verification code, scripts and build helpers | MIT License | `LICENSE` |
| Certificates, witness data, tables and documentation | CC BY 4.0 | `LICENSE-DATA` |
| Manuscript (LaTeX, PDF and its Markdown copy) | All rights reserved | `LICENSE-MANUSCRIPT` |

Copyright (c) 2026 Thomas Shanahan.

`THIRD_PARTY_NOTICES.md` gives the notice for the data derived from Ricardo Pinho's certificate.

## Citation

See `CITATION.cff`.
