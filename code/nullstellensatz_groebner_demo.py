"""Small computational checks related to the Nullstellensatz.

This is not used in the proof. It is a quick SymPy sanity check for the
Rabinowitsch trick and radical membership in a toy ideal.
"""

from sympy import groebner, symbols


def main() -> None:
    x, y, t = symbols("x y t")

    ideal_basis = [x**2, x * y]
    basis = groebner(ideal_basis, x, y, order="lex")
    _, remainder = basis.reduce(x**2)
    print("Groebner basis for (x^2, xy):", basis)
    print("Remainder of x^2 modulo (x^2, xy):", remainder)
    print("Interpretation: x is in sqrt((x^2, xy)) because x^2 is in the ideal.")

    rabinowitsch_basis = groebner([x**2, x * y, t * x - 1], t, x, y, order="lex")
    contains_one = any(poly.as_expr() == 1 for poly in rabinowitsch_basis.polys)
    print("Groebner basis for (x^2, xy, tx - 1):", rabinowitsch_basis)
    print("Contains 1:", contains_one)
    print("Interpretation: adjoining tx - 1 makes the ideal the unit ideal.")


if __name__ == "__main__":
    main()
