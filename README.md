# Anderson and Weippert's conjecture on the order of controlled-qudit targets

**Authors:** Haobo Ma, Wenlin Zhang

We prove Anderson and Weippert's conjecture (Section 4, page 7) that a single-active-block controlled gate at prime local dimension p can lie in the Clifford hierarchy only if its target has prime-power order, by computing the exact gcd of the coefficients of iterated control-shift commutators. With d ≥ 1 control qudits and one active computational basis state, level k forces the full target order to divide p^max(0,floor(k/(p−1))−d+1). Scalar targets attain this bound at every level.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25423515](https://doi.org/10.5281/zenodo.25423515)
- Concept DOI: [https://doi.org/10.5281/zenodo.25423514](https://doi.org/10.5281/zenodo.25423514)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [anderson-weippert-2024-qudit-controlled-order](https://mathesis-omega-research.apps.chrono-ai.fun/papers/anderson-weippert-2024-qudit-controlled-order?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Anderson and Weippert's conjecture on the order of controlled-qudit targets. Mathesis, version 2. https://doi.org/10.5281/zenodo.25423515

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/Quantum/Algebra/AndersonWeippertQuditControlledOrder.lean#L209) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/Quantum/Algebra/AndersonWeippertQuditControlledOrder.lean#L209) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/Quantum/Algebra/AndersonWeippertQuditControlledOrder.lean#L209) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
