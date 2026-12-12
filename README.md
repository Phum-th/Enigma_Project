# Enigma Simulator — Phase 1

A text-based simplified three-rotor Enigma I simulator using Python 3.10+ and the standard library.

## Scope
- Historical rotors I, II, III and reflector B.
- Optional reciprocal plugboard pairs (maximum 10).
- Rotor windows are configurable; all ring settings are fixed at A.
- Implements pre-keypress stepping and middle-rotor double-stepping.
- Uppercases and processes A–Z only; spaces, digits and punctuation are discarded and do not advance rotors.
- No GUI, network protocol, Bombe/codebreaking implementation, or adjustable ring settings.

## Run
```bash
python enigma.py
```

## Tests
```bash
python -m unittest -v test_enigma_public_simplified.py
python -m unittest -v test_enigma_student.py
```

## Reference vectors
With rotors I–II–III, reflector B, windows AAA, and no plugboard pairs:
- AAAAA -> BDZGO
- HELLOWORLD -> ILBDAAMTAZ
