# Computational Tools

This project is primarily proof-theoretic, so computation is optional. The local
virtual environment includes `sympy` for lightweight Groebner-basis checks.

## Installed package

| Tool | Purpose | Notes |
|------|---------|-------|
| SymPy | Symbolic algebra and Groebner bases | Installed with `uv add sympy`; useful for small ideal-membership checks and Rabinowitsch-trick examples. |

## Local example

- `code/nullstellensatz_groebner_demo.py`: verifies a toy radical-membership case
  and shows that adding `tx - 1` to an ideal can produce the unit ideal, matching
  the computational form of the Rabinowitsch trick.

Run it with:

```bash
source .venv/bin/activate
python code/nullstellensatz_groebner_demo.py
```

## Not installed

SageMath, Macaulay2, and Singular are stronger tools for serious computational
algebra, but they are not needed for the planned standalone proof.
