# A Counterexample to Mather's Differentiability Conjecture and Irrational Corners of Stable Norms

[Paper](paper.pdf) · [LaTeX source](source/main.tex) · [Finite checks](check.py) · [Changelog](CHANGELOG.md)

For a smooth time-periodic Tonelli Lagrangian on the six-torus, the average action can have a vertex at (√2, 0, 0, 0, 0, 0). The rotation has irrationality one, yet the average action has no nonzero direction of two-sided differentiability there. This contradicts the conjecture recorded by [Massart, page 3](https://arxiv.org/pdf/math/0612019#page=3).

The construction also realizes stable norm balls with irrational corners. In dimension at least eleven, given any nonzero direction, we construct a smooth periodic Riemannian metric for which the space of two-sided differentiability directions there has dimension exactly three. The metric may depend on the chosen direction.

## Verification

Run `python check.py` with Python 3.10 or later. This checks exact finite instances of the digit recurrence, moving observations, dyadic time decoding, pulse arithmetic and dimension formulas. The general results are proved in the text. No Lean formalization is claimed.

## Reproduction

Run `cd source` and `tectonic main.tex` to build main.pdf. The source archive has main.tex at its root. SHA256SUMS covers the PDF, TeX archive and verification script.

## Contributions and research support

OpenAI Codex agents developed the arguments and wrote the paper under the direction of [Akram Younso](mailto:AkramYounso@protonmail.com), project director and contact. We welcome support for further research and formal verification, particularly access to AI models and computing resources.

The manuscript and TeX source are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
