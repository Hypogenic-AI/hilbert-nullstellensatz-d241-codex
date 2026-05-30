# Resources Catalog

## Summary

This catalog records resources gathered for the project "Standalone Proof for
Hilbert's Nullstellensatz Theorem."

- PDFs downloaded: 13
- Paper-finder result files: 2 JSONL files in `paper_search_results/`
- Chunk manifests: 13 in `papers/pages/`
- Computational tools set up: 1 Python package (`sympy`) plus one demo script

## Papers

| Title | Authors | Year | File | Key Results |
|-------|---------|------|------|-------------|
| A new proof of Hilbert's Nullstellensatz | Oscar Zariski | 1947 | `papers/zariski_1947_new_proof_nullstellensatz.pdf` | Original short proof; reduction to Zariski's lemma; Rabinowitsch reduction. |
| The Hilbert Nullstellensatz | Daniel R. Grayson | 2001 | `papers/grayson_hilbert_nullstellensatz_shortproof.pdf` | Concise Zariski-style proof avoiding Noether normalization. |
| Hilbert's Nullstellensatz | Daniel Allcock | 2005 | `papers/allcock_hilberts_nullstellensatz.pdf` | Student-friendly denominator proof of Zariski's lemma and Rabinowitsch. |
| Maximal Ideals in Polynomial Rings | Keith Conrad | current notes | `papers/conrad_maximal_ideals_polynomial_rings.pdf` | Detailed Zariski lemma, weak/strong forms, radical correspondence. |
| A one-line undergraduate proof of Zariski's lemma and Hilbert's nullstellensatz | Alborz Azarang | 2015 | `papers/1506.08376_azarang_one_line_zariski_lemma.pdf` | Minimal proof of Zariski's lemma. |
| Munshi's Proof of the Nullstellensatz | J. Peter May | 2003 | `papers/may_2003_munshi_proof_nullstellensatz.pdf` | Undergraduate proof via Munshi/Kaplansky theorem. |
| On Munshi's Proof of the Nullstellensatz | Richard G. Swan | n.d. | `papers/swan_on_munshi_proof_nullstellensatz.pdf` | Short localization/integrality proof and Jacobson-ring consequence. |
| Early proofs of Hilbert's Nullstellensatz | Jan Stevens | 2023 | `papers/2309.14024_stevens_early_proofs_nullstellensatz.pdf` | Historical proof techniques: Rabinowitsch, elimination, primary decomposition. |
| A proof of Hilbert's Nullstellensatz based on Groebner bases | Lev Glebsky | 2012 | `papers/1204.3128_glebsky_groebner_nullstellensatz.pdf` | Groebner-basis proof of weak Nullstellensatz. |
| Nullstellensatz Revisited | J. M. Almira | 2007 | `papers/almira_2007_nullstellensatz_revisited.pdf` | Groebner-basis proof of maximal-ideal form over `C`. |
| Algebraic Geometry | J. S. Milne | 2024 version | `papers/milne_algebraic_geometry_notes.pdf` | Standard notes with weak/strong theorem and radical correspondence. |
| Algebraic Geometry | Andreas Gathmann | 2002/2003 notes | `papers/gathmann_algebraic_geometry_notes.pdf` | Introductory affine/projective Nullstellensatz exposition. |
| Abstract Algebra | Paul B. Garrett | online notes | `papers/garrett_abstract_algebra_commutative_rings_background.pdf` | Background on ideals, quotients, maximal ideals, fields. |

Additional paper-finder result not downloaded:

| Title | Authors | Reason |
|-------|---------|--------|
| Commutative Algebra | Dietrich Burde | The University of Vienna catalog exposes metadata only; no PDF link was visible. Catalog URL: https://ucrisportal.univie.ac.at/de/publications/commutative-algebra/ |

## Prior Results Catalog

| Result | Source | Statement Summary | Used For |
|--------|--------|-------------------|----------|
| Hilbert basis theorem | Milne, Gathmann, May | If `A` is Noetherian, then `A[x]` is Noetherian. | Finite generation of ideals and maximal-ideal existence in polynomial rings. |
| Zariski's lemma | Zariski, Conrad, Milne, Allcock, Azarang | A field finitely generated as a `k`-algebra is finite algebraic over `k`. | Weak Nullstellensatz. |
| Maximal ideals over algebraically closed fields | Conrad, May, Milne | Maximal ideals of `k[x_1,...,x_n]` are exactly point ideals. | Weak form and point correspondence. |
| Weak Nullstellensatz | Conrad, Milne, May | Proper ideals in `k[x_1,...,x_n]` have common zeros in `k^n`. | Starting point for strong form. |
| Rabinowitsch trick | Zariski, Allcock, Conrad, Milne | Add `tg - 1`; no common zero implies unit ideal; substitute `t=1/g`. | Strong Nullstellensatz. |
| Strong Nullstellensatz | Conrad, Milne, Gathmann | `I(V(I)) = sqrt(I)`. | Radical ideal/algebraic set correspondence. |
| Jacobson-ring formulation | Swan, Conrad, Stacks Project | Finite type algebras over fields are Jacobson; radicals are intersections of maximal ideals. | Alternative proof route and conceptual generalization. |
| Groebner-basis membership | Glebsky, Almira | Groebner bases give constructive ideal membership certificates. | Optional computational appendix. |

## Computational Tools

| Tool | Purpose | Location | Notes |
|------|---------|----------|-------|
| SymPy | Lightweight Groebner-basis computations | `.venv` package; demo in `code/nullstellensatz_groebner_demo.py` | Installed with `uv add sympy`. |

See `code/README.md` for usage.

## Resource Gathering Notes

Search strategy:

- Used paper-finder first as required.
- Followed with manual searches for theorem name, Zariski's lemma, Rabinowitsch
  trick, Groebner-basis proofs, and historical proofs.
- Prioritized open PDFs from arXiv, author homepages, AMS, and lecture-note sites.

Selection criteria:

- Must directly prove weak/strong Nullstellensatz, Zariski's lemma, or
  Rabinowitsch's trick.
- Must help a first-principles proof rather than a specialized generalization.
- Expository notes were included when they precisely state prerequisite lemmas.

Challenges encountered:

- One paper-finder query timed out; manual search covered the gap.
- Burde's `Commutative Algebra` notes were found only as metadata.
- AMS initially returned 403 for Zariski's PDF; retrying with a browser user
  agent succeeded.

## Recommendations for Proof Construction

1. Use the Zariski-lemma route as the main proof.
2. Reprove all supporting lemmas explicitly: Hilbert basis theorem, maximal ideals
   in Noetherian rings, infinite irreducibles in `k[t]`, Zariski's lemma, and
   Rabinowitsch.
3. Use Conrad and Milne for precise theorem statements; use Allcock and Grayson
   to simplify the exposition.
4. Keep Groebner bases and Jacobson rings as optional remarks or appendices.
