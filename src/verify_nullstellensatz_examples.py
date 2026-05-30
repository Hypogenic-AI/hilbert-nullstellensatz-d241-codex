"""Deterministic checks supporting the Nullstellensatz proof.

The script does not prove the theorem. It verifies small examples that mirror
the proof mechanisms used in the report:

1. radical membership appears as a power lying in an ideal;
2. Rabinowitsch's trick turns such membership into a unit ideal certificate;
3. algebraic closedness is necessary for the weak Nullstellensatz.
"""

from __future__ import annotations

import json
import platform
import sys
from pathlib import Path

import sympy as sp


def contains_unit(groebner_basis: sp.polys.polytools.GroebnerBasis) -> bool:
    """Return True when a Groebner basis explicitly contains 1 or -1."""

    return any(sp.expand(poly.as_expr()) in (sp.Integer(1), sp.Integer(-1)) for poly in groebner_basis.polys)


def remainder_is_zero(groebner_basis: sp.polys.polytools.GroebnerBasis, expr: sp.Expr) -> bool:
    """Check ideal membership by reducing an expression modulo a Groebner basis."""

    _, remainder = groebner_basis.reduce(expr)
    return sp.expand(remainder) == 0


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    results_dir = root / "results"
    results_dir.mkdir(exist_ok=True)

    x, y, t = sp.symbols("x y t")

    # Example: I = (x^2, xy). Over an algebraically closed field,
    # V(I) is the line x = 0, so I(V(I)) = (x) = sqrt(I).
    ideal_basis = [x**2, x * y]
    ideal_gb = sp.groebner(ideal_basis, x, y, order="lex")

    x_in_ideal = remainder_is_zero(ideal_gb, x)
    x_square_in_ideal = remainder_is_zero(ideal_gb, x**2)

    # Rabinowitsch for g = x: add tx - 1. Since x vanishes on V(I),
    # the enlarged ideal should be the whole ring.
    rabinowitsch_x_gb = sp.groebner([x**2, x * y, t * x - 1], t, x, y, order="lex")
    rabinowitsch_x_contains_unit = contains_unit(rabinowitsch_x_gb)
    explicit_certificate_holds = sp.expand(t**2 * x**2 - (t * x - 1) * (t * x + 1) - 1) == 0

    # Contrast with g = y. The polynomial y does not vanish on the line x = 0,
    # and the enlarged ideal remains proper.
    rabinowitsch_y_gb = sp.groebner([x**2, x * y, t * y - 1], t, x, y, order="lex")
    rabinowitsch_y_contains_unit = contains_unit(rabinowitsch_y_gb)

    # Non-algebraically-closed counterexample: x^2 + 1 has no real root, but
    # it generates a proper ideal in R[x]. Over QQ, properness is detected by
    # the Groebner basis not containing 1.
    real_counterexample_gb = sp.groebner([x**2 + 1], x, order="lex", domain=sp.QQ)
    x2_plus_1_contains_unit = contains_unit(real_counterexample_gb)
    discriminant = sp.discriminant(x**2 + 1, x)

    data = {
        "environment": {
            "python": sys.version.split()[0],
            "sympy": sp.__version__,
            "platform": platform.platform(),
        },
        "radical_membership_example": {
            "ideal": "(x^2, x*y)",
            "groebner_basis": [str(poly.as_expr()) for poly in ideal_gb.polys],
            "x_in_I": x_in_ideal,
            "x_squared_in_I": x_square_in_ideal,
            "interpretation": "x is not in I, but x^2 is in I, so x is in sqrt(I).",
        },
        "rabinowitsch_positive_example": {
            "enlarged_ideal": "(x^2, x*y, t*x - 1)",
            "groebner_basis": [str(poly.as_expr()) for poly in rabinowitsch_x_gb.polys],
            "contains_unit": rabinowitsch_x_contains_unit,
            "explicit_certificate": "1 = t^2*x^2 - (t*x - 1)*(t*x + 1)",
            "explicit_certificate_holds": explicit_certificate_holds,
        },
        "rabinowitsch_negative_example": {
            "enlarged_ideal": "(x^2, x*y, t*y - 1)",
            "groebner_basis": [str(poly.as_expr()) for poly in rabinowitsch_y_gb.polys],
            "contains_unit": rabinowitsch_y_contains_unit,
            "interpretation": "y does not vanish on V(x^2,xy), so no unit certificate appears.",
        },
        "non_algebraically_closed_counterexample": {
            "ideal": "(x^2 + 1) in R[x]",
            "proper_over_QQ_model": not x2_plus_1_contains_unit,
            "discriminant": str(discriminant),
            "has_real_root": False,
            "interpretation": "The ideal is proper, but the real zero set is empty.",
        },
    }

    json_path = results_dir / "computational_verification.json"
    md_path = results_dir / "computational_verification.md"

    json_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(
        "\n".join(
            [
                "# Computational Verification",
                "",
                "These deterministic SymPy checks support the proof examples.",
                "",
                "## Environment",
                "",
                f"- Python: {data['environment']['python']}",
                f"- SymPy: {data['environment']['sympy']}",
                f"- Platform: {data['environment']['platform']}",
                "",
                "## Radical Membership",
                "",
                "- Ideal: `(x^2, x*y)`",
                f"- Groebner basis: `{data['radical_membership_example']['groebner_basis']}`",
                f"- `x in I`: `{x_in_ideal}`",
                f"- `x^2 in I`: `{x_square_in_ideal}`",
                "- Conclusion: `x` is in `sqrt(I)` because `x^2` is in `I`.",
                "",
                "## Rabinowitsch Positive Check",
                "",
                "- Enlarged ideal: `(x^2, x*y, t*x - 1)`",
                f"- Contains unit: `{rabinowitsch_x_contains_unit}`",
                "- Explicit certificate: `1 = t^2*x^2 - (t*x - 1)*(t*x + 1)`",
                f"- Certificate verified symbolically: `{explicit_certificate_holds}`",
                "",
                "## Rabinowitsch Negative Check",
                "",
                "- Enlarged ideal: `(x^2, x*y, t*y - 1)`",
                f"- Contains unit: `{rabinowitsch_y_contains_unit}`",
                "- Conclusion: no unit certificate appears because `y` does not vanish on `V(x^2,xy)`.",
                "",
                "## Non-Algebraically-Closed Counterexample",
                "",
                "- Ideal: `(x^2 + 1)` in `R[x]`",
                f"- Properness check over `QQ`: `{not x2_plus_1_contains_unit}`",
                f"- Discriminant: `{discriminant}`",
                "- Conclusion: the ideal is proper but has no real zero.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
