# Definitions and Prerequisite Lemmas

This file fixes notation for the standalone proof of the weak and strong
Nullstellensatz. Throughout, rings are commutative with identity.

## Basic Algebraic Notation

- `k` is a field.
- `A = k[x_1,...,x_n]` is the polynomial ring in `n` variables over `k`.
- For an ideal `I` of `A`,
  `V(I) = {a in k^n : f(a) = 0 for every f in I}`.
- For a subset `X` of `k^n`,
  `I(X) = {f in A : f(a) = 0 for every a in X}`.
- The radical of an ideal `I` is
  `sqrt(I) = {f in A : f^N in I for some integer N >= 1}`.
- A point ideal associated to `a = (a_1,...,a_n) in k^n` is
  `m_a = (x_1-a_1,...,x_n-a_n)`.

## Noetherian Rings

A ring `R` is Noetherian if every ascending chain of ideals stabilizes. Equivalently,
every ideal of `R` is finitely generated.

### Lemma 1: Maximal Ideals in Noetherian Rings

If `R` is Noetherian and `I` is a proper ideal of `R`, then `I` is contained in a
maximal ideal.

Reason: among all proper ideals containing `I`, choose one that is maximal under
inclusion. This is possible because an endless strictly increasing chain is
forbidden in a Noetherian ring. A proper ideal maximal among proper ideals is a
maximal ideal by definition.

### Lemma 2: Hilbert Basis Theorem

If `R` is Noetherian, then `R[x]` is Noetherian. Hence every polynomial ring
`k[x_1,...,x_n]` over a field is Noetherian.

The proof is included in the main proof file. Its only input is the Noetherian
property of `R` and the leading coefficient of a polynomial.

## Algebraic and Integral Elements

Let `B` be a ring containing a subring `R`.

- An element `b in B` is algebraic over a field `F` if it satisfies a nonzero
  polynomial with coefficients in `F`.
- An element `b in B` is integral over `R` if it satisfies a monic polynomial
  with coefficients in `R`.
- The ring `B` is integral over `R` if every element of `B` is integral over `R`.

### Lemma 3: Finite Algebraic Generation Gives Finite Dimension

If `F` is a field and `u_1,...,u_m` are algebraic over `F`, then
`F[u_1,...,u_m]` is a finite-dimensional vector space over `F`. In particular,
it is a field when it is a domain containing `F`.

Reason: adjoining one algebraic element of degree `d` gives a vector space
spanned by `1,u,...,u^{d-1}`. Repeat this finitely many times.

Algebraicity is transitive: if `E/F` is algebraic and `v` is algebraic over
`E`, then `v` is algebraic over `F`. The coefficients of one algebraic equation
for `v` generate a finite extension of `F`, reducing the claim to the finite
algebraic generation argument above.

If `b_1,...,b_m` are integral over a ring `R`, then `R[b_1,...,b_m]` is integral
over `R`. The same spanning argument works with monic equations: powers above a
fixed degree can be reduced to lower powers with coefficients in `R`.

### Lemma 4: Integrality Field Criterion

Let `R` be a domain and `B` an integral extension of `R`. If `B` is a field, then
`R` is a field.

Reason: for nonzero `r in R`, the inverse `r^{-1}` belongs to `B`. Since `B` is
integral over `R`, `r^{-1}` satisfies a monic equation over `R`. Multiplying that
equation by a suitable power of `r` expresses `r^{-1}` as an element of `R`.

## Polynomial Facts in One Variable

For every field `F`, the ring `F[t]` is Euclidean by degree, hence it is a
principal ideal domain and irreducible polynomials are prime.

### Lemma 5: Infinitely Many Irreducibles in `F[t]`

For every field `F`, the ring `F[t]` has infinitely many monic irreducible
polynomials.

Proof idea: if `p_1,...,p_s` were all of them, factor the nonconstant polynomial
`p_1...p_s + 1`. Any irreducible factor of this polynomial is not among the
`p_i`, because division by any `p_i` leaves remainder `1`.

### Lemma 6: A One-Variable Localization Is Not a Field

If `f` is a nonzero polynomial in `F[t]`, then `F[t,1/f]` is not a field.

Reason: choose a monic irreducible `p` that does not divide `f`. If `p` were
invertible in `F[t,1/f]`, then for some `a in F[t]` and `m >= 0` we would have
`p a = f^m`. Since `p` is prime, this would force `p` to divide `f`, a
contradiction.

## Geometric Facts

Evaluation at a point `a = (a_1,...,a_n)` defines a ring map
`ev_a: k[x_1,...,x_n] -> k`, `f -> f(a)`. Its kernel is the point ideal
`m_a = (x_1-a_1,...,x_n-a_n)`, so `A/m_a` is isomorphic to `k` and `m_a` is
maximal.
