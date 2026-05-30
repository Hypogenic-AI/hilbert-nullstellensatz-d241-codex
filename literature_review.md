# Literature Review: Standalone Proof for Hilbert's Nullstellensatz

## Review Scope

Research question: Can the weak and strong forms of Hilbert's Nullstellensatz be
proved from first principles in a way accessible to readers with basic ring theory?

Inclusion criteria: sources proving the weak or strong Nullstellensatz, sources
proving Zariski's lemma or its variants, sources explaining Rabinowitsch's trick,
and standard notes that define the ideal-variety correspondence precisely.

Exclusion criteria: specialized noncommutative, real, differential, quaternionic,
finite-field, or effective Nullstellensatze unless they illuminate proof strategy.

Sources searched: paper-finder service, arXiv, Semantic Scholar metadata, author
homepages, AMS, Stacks Project, and open lecture-note repositories.

Search log:

| Date | Query | Source | Result |
|------|-------|--------|--------|
| 2026-05-30 | "Hilbert Nullstellensatz standalone proof weak strong Zariski lemma Rabinowitsch trick" | paper-finder | 30 results; core relevant items included May/Munshi, Almira, Azarang, Garrett, Burde metadata. |
| 2026-05-30 | "Zariski lemma Hilbert Nullstellensatz proof algebraically closed field finitely generated algebra" | paper-finder | Timed out; manual search used. |
| 2026-05-30 | "Hilbert Nullstellensatz proof Zariski lemma PDF lecture notes" | web | Located Conrad, Allcock, Milne, Gathmann, Stacks Project. |
| 2026-05-30 | "Early proofs of Hilbert's Nullstellensatz" and arXiv searches | web/arXiv | Located Stevens, Glebsky, Azarang. |

## Key Definitions

Let `k` be a field and `A = k[x_1,...,x_n]`.

`V(I)`: the set of points `a in k^n` such that `f(a)=0` for every `f in I`.

`I(X)`: the ideal of all polynomials in `A` vanishing on every point of `X`.

Radical: `sqrt(I) = { f in A : f^m in I for some m >= 1 }`. An ideal is radical
when `I = sqrt(I)`.

Algebraically closed field: every nonconstant polynomial in `k[x]` has a root in
`k`; equivalently every finite algebraic extension of `k` is `k`.

Weak Nullstellensatz: if `k` is algebraically closed, every maximal ideal of
`k[x_1,...,x_n]` is `(x_1-a_1,...,x_n-a_n)` for a unique point `a in k^n`.
Equivalently, every proper ideal of `k[x_1,...,x_n]` has a common zero in `k^n`.

Strong Nullstellensatz: if `k` is algebraically closed, then
`I(V(I)) = sqrt(I)` for every ideal `I` of `k[x_1,...,x_n]`.

Zariski's lemma: if a field `L` is finitely generated as a `k`-algebra, then `L`
is algebraic, in fact finite-dimensional, over `k`.

Rabinowitsch trick: to prove `g in sqrt((f_1,...,f_r))`, consider the ideal
`(f_1,...,f_r, t g - 1)` in `k[x_1,...,x_n,t]`. If `g` vanishes on the common
zeros of the `f_i`, this ideal has no zero; the weak Nullstellensatz makes it the
unit ideal, and substituting `t = 1/g` yields a power of `g` in `(f_1,...,f_r)`.

## Key Sources

### Zariski 1947: "A new proof of Hilbert's Nullstellensatz"

Zariski reduces the strong theorem to the weak form by reproducing Rabinowitsch's
argument, then reduces the weak form to the statement that a finite integral
domain `K[xi_1,...,xi_n]` that is a field is algebraic over `K`. His first proof
uses an induction and a denominator argument: if one generator were
transcendental, every polynomial in `K[xi_1]` would divide a power of a fixed
polynomial, impossible in a one-variable polynomial ring with infinitely many
irreducibles. This is the historically central proof to emulate for a
self-contained exposition.

### Conrad: "Maximal Ideals in Polynomial Rings"

Conrad gives a detailed path from integral extensions to Zariski's lemma, then to
the weak and strong Nullstellensatz. Especially useful are: integral-over-a-field
implies finite module generation; integral domain extension `B/A` with `B`
integral has `A` a field iff `B` is a field; Zariski's lemma; maximal ideals over
algebraically closed fields; weak Nullstellensatz; and the strong theorem via
Rabinowitsch. This is the best source for filling in every ring-theoretic lemma.

### Allcock: "Hilbert's Nullstellensatz"

Allcock aims at first-time commutative algebra students. The key theorem is that
if a field extension `K/k` is finitely generated as a `k`-algebra, then `K/k` is
algebraic. The proof uses rational function fields, finitely many denominators,
and the existence of infinitely many irreducible polynomials in `k[x]`. It then
proves the weak theorem by applying this to `k[x_1,...,x_n]/m`, and proves the
strong theorem by Rabinowitsch. This route is very readable, though it uses the
language of transcendence degree.

### Milne and Gathmann lecture notes

Milne gives a compact standard development: Hilbert basis theorem, Zariski
topology, weak Nullstellensatz via Zariski's lemma, strong Nullstellensatz via
Rabinowitsch, and the bijection between algebraic sets and radical ideals.
Gathmann gives a clear introductory ideal-variety narrative and explicitly notes
where algebraic closedness is required. Gathmann's proof of the maximal-ideal
form is specialized to `C`, so it is less suitable as the main proof over an
arbitrary algebraically closed field, but useful pedagogically.

### Azarang, Grayson, May/Munshi, and Swan

Azarang gives a two-page short proof of Zariski's lemma based on the fact that
the fraction field of a PID with infinitely many primes is not obtained by
inverting finitely many elements. Grayson gives a short Zariski-style proof that
avoids Noether normalization. May presents Munshi's elementary proof using
Kaplansky's finite-type/G-domain ideas; Swan gives a shorter localization and
integrality variant and derives the Jacobson-ring formulation. These are valuable
for alternative proof routes, but the G-domain/Jacobson route is less transparent
for the target audience than the direct Zariski-lemma path.

### Groebner-basis alternatives: Almira and Glebsky

Almira proves the maximal ideal form over `C` using Groebner bases, integral
dependence, and either the fundamental theorem of algebra or Gelfand-Mazur.
Glebsky proves the weak theorem using Groebner bases over a PID and an induction
on variables. These sources are useful for computational verification and
algorithmic intuition, but they introduce machinery not needed for a first
principles proof.

### Stevens: early proofs

Stevens surveys Rabinowitsch's reduction, Hilbert's elimination-based original
proof, Lasker's primary-decomposition proof, and van der Waerden's specialization
proof. The main value for this project is contextual: modern short proofs are not
Hilbert's original proof, and Rabinowitsch is the standard efficient bridge from
weak to strong.

## Known Results to Use or Reprove

| Result | Source | Precise role |
|--------|--------|--------------|
| Hilbert basis theorem | Milne, Gathmann, May | Ensures polynomial-ring ideals are finitely generated; useful for strong theorem and maximal-ideal existence without Zorn. |
| Proper ideals lie in maximal ideals | standard ring theory; Conrad | Needed to reduce a proper ideal to a maximal ideal in the weak theorem. In a Noetherian ring, ACC suffices. |
| Infinitely many monic irreducibles in `k[t]` | Zariski, Allcock, Milne, May | Denominator obstruction in Zariski's lemma. |
| Integral extension field criterion | Conrad, Almira, Swan | If `B/A` is integral and both domains, then `B` field implies `A` field. |
| Zariski's lemma | Zariski, Conrad, Milne, Azarang, Grayson | Main algebraic engine for weak Nullstellensatz. |
| Weak Nullstellensatz | Conrad, Milne, Allcock, May | Converts maximal ideals into points and proves common-zero existence for proper ideals. |
| Rabinowitsch trick | Zariski, Allcock, Conrad, Milne, May | Converts weak form to strong form. |
| Radical ideal correspondence | Conrad, Milne, Gathmann | Gives the final geometry-algebra bijection. |

## Proof Techniques

Recommended main technique: Zariski's lemma plus Rabinowitsch. It is short,
standard, works over any algebraically closed field, and can be made fully
self-contained by proving the needed field and ideal lemmas.

Alternative technique: Allcock's denominator proof. It is highly readable and can
replace the integral-dependence presentation of Zariski's lemma, but it relies on
transcendence degree. If the intended audience has not seen transcendence degree,
Conrad's induction proof of Zariski's lemma may be easier to formalize.

Computational technique: Groebner bases. Useful in an appendix to show ideal
membership certificates and Rabinowitsch certificates, but not suitable for a
"basic ring theory" first proof.

Historical technique: elimination/resultants and primary decomposition. These
are important context but too heavy for the stated goal.

## Gaps and Opportunities

The theorem is classical and not an open problem. The opportunity is expository:
write a proof that does not silently cite Noether normalization, dimension theory,
scheme language, primary decomposition, or Groebner bases.

Main risk: hiding non-basic facts. A genuinely standalone proof should explicitly
prove or clearly isolate:

- Hilbert basis theorem for `k[x_1,...,x_n]`.
- Existence of maximal ideals in Noetherian rings.
- Infinite irreducibles in `k[t]`.
- The finite-generated-field-as-algebra lemma.
- The denominator-clearing step in Rabinowitsch.

## Recommended Proof Strategy

1. Establish ring-theory preliminaries: ideals, prime/maximal ideals, quotient
   fields, algebraic extensions, radicals, and the Hilbert basis theorem.
2. Prove Zariski's lemma using the denominator obstruction in `k[t]`.
3. Prove the weak Nullstellensatz: for maximal `m`, the quotient
   `k[x_1,...,x_n]/m` is a finitely generated field over `k`, hence equals `k`.
4. Derive the common-zero version for proper ideals by containment in a maximal
   ideal.
5. Prove the strong Nullstellensatz using Rabinowitsch.
6. State the radical ideal/algebraic set correspondence as the final consequence.

This path is the most aligned with the hypothesis: it is self-sustaining,
field-independent, and understandable after basic ring theory plus a small number
of explicitly proved lemmas.
