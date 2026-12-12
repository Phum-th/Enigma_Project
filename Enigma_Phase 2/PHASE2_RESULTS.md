# Phase 2 Results

All intercepts are synthetic classroom data.

## Part B — Intercept A
- Valid crib offsets after no-self-encryption filtering: `0, 2, 3, 4, 7, 8, 11, 13`.
- At offset 0, all 17,576 starting windows were searched for rotor order I-II-III.
- Exact match: rotor windows `MCK`, offset `0`.
- Searching all valid offsets produced no additional matches.
- Full decrypted text: `WETTERVORHERSAGEFOLGTAMMORGEN`.
- Runtime observed: about 1.14 s for offset 0; about 9.85 s for all valid offsets.

A two-letter `WE` crib at offset 0 leaves 25 matching starting windows in the same rotor order, illustrating non-uniqueness.

## Part C — Intercept B
- Highest-degree menu letter: `E` (degree 5).
- One surviving guided partial stop: windows `PRA`, test hypothesis `E -> N`.
- Inferred plugboard pairs: `AT`, `EN`, `RS`.
- Inferred fixed/unplugged letters: `B, C, F, H, L, O, U`.
- Checked edges: 13; unresolved edges: 3.
- This is a partial Bombe-inspired stop, not automatically a complete key.

## Part D — Candidate check
Using `PRA` and the inferred pairs `AT`, `EN`, `RS` as a complete plugboard hypothesis:
- `matches_crib = True`
- Full plaintext: `WETTERVORHERSAGEFOLGTAMMORGEN`

## Tests
- Public unit tests: 8 passed.
- Additional student tests: 3 passed.
- Total unit tests: 11 passed.
- Doctests: 7 passed.

The guided propagation checks only the constraints it reaches; unresolved edges and other unknown plugboard settings must not be presented as solved.
