# Computational Verification

These deterministic SymPy checks support the proof examples.

## Environment

- Python: 3.12.8
- SymPy: 1.14.0
- Platform: Linux-5.15.0-177-generic-x86_64-with-glibc2.35

## Radical Membership

- Ideal: `(x^2, x*y)`
- Groebner basis: `['x**2', 'x*y']`
- `x in I`: `False`
- `x^2 in I`: `True`
- Conclusion: `x` is in `sqrt(I)` because `x^2` is in `I`.

## Rabinowitsch Positive Check

- Enlarged ideal: `(x^2, x*y, t*x - 1)`
- Contains unit: `True`
- Explicit certificate: `1 = t^2*x^2 - (t*x - 1)*(t*x + 1)`
- Certificate verified symbolically: `True`

## Rabinowitsch Negative Check

- Enlarged ideal: `(x^2, x*y, t*y - 1)`
- Contains unit: `False`
- Conclusion: no unit certificate appears because `y` does not vanish on `V(x^2,xy)`.

## Non-Algebraically-Closed Counterexample

- Ideal: `(x^2 + 1)` in `R[x]`
- Properness check over `QQ`: `True`
- Discriminant: `-4`
- Conclusion: the ideal is proper but has no real zero.
