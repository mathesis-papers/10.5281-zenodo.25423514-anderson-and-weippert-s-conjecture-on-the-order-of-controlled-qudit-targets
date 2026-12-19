# Anderson and Weippert’s conjecture on the order of controlled-qudit targets

Haobo Ma and Wenlin Zhang. Creative Commons Attribution 4.0 International.

Build the PDF with Tectonic 0.17.0 by running `tectonic note.tex`. With a standard LaTeX installation, run `pdflatex note.tex` twice. The bibliography is in the main source.

Run `python3 verify.py` to compare the cyclic difference recurrence with a folded binomial sum and verify the gcd formula for the first eight primes and orders 1–24. The checker also enumerates mixed difference orders for one through four controls at total orders 1–16 and compares their minimum gcd with the formula.

The note gives written proofs of the exact gcd, the sharp full-order bound for a single active block, equality for scalar targets, and the two block conditions. The linked Lean declaration proves the one-control prime-power order corollary. The checker verifies the stated finite coefficient identities.
