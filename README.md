# Standalone Proof for Hilbert's Nullstellensatz

This workspace contains a first-principles proof package for the weak and strong
forms of Hilbert's Nullstellensatz. The main proof is written for readers with
basic ring theory and avoids Noether normalization, dimension theory, schemes,
primary decomposition, and Groebner bases in the main line.

## Key Results

- Proves the Hilbert basis theorem by a leading-coefficient argument.
- Proves Zariski's lemma using a one-variable denominator obstruction.
- Derives the weak Nullstellensatz for maximal ideals and proper ideals.
- Derives the strong Nullstellensatz, `I(V(I)) = sqrt(I)`, by Rabinowitsch's
  trick.
- Includes deterministic SymPy checks illustrating radical membership,
  Rabinowitsch certificates, and the need for algebraic closedness.

## Reproduce Verification

```bash
source .venv/bin/activate
python src/verify_nullstellensatz_examples.py
```

Outputs are written to:

- `results/computational_verification.md`
- `results/computational_verification.json`

## File Structure

- `REPORT.md`: primary research report with theorem statements, proofs,
  verification, limitations, and references.
- `planning.md`: motivation, novelty assessment, proof strategy, and validation
  plan.
- `definitions.md`: notation and prerequisite lemmas.
- `results/standalone_proof.md`: detailed standalone proof.
- `src/verify_nullstellensatz_examples.py`: reproducible symbolic checks.
- `literature_review.md` and `resources.md`: pre-gathered resource synthesis.

See [REPORT.md](REPORT.md) for the complete result.
