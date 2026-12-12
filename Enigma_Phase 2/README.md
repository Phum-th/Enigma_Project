# Phase 2: Breaking Enigma — Simplified Bombe Simulator

This is a classroom Bombe-inspired cryptanalysis project, not a faithful software replica of the wartime Turing–Welchman Bombe.

## Included files
- `enigma_starter_simplified.py` — completed Phase 1 dependency.
- `bombe_starter_simplified.py` — completed Phase 2 TODOs 1–7.
- `test_bombe_public_simplified.py` — supplied public tests.
- `test_bombe_student.py` — three additional tests.
- `phase2_intercepts_simplified.txt` — synthetic intercepts.
- `Enigma_Phase2_Student_Handout.docx` — original handout.
- `Enigma_Phase2_Answers_and_Report.docx` — answers and results.
- `PHASE2_RESULTS.md` — concise computed results.

## Run
```bash
python -m doctest -v bombe_starter_simplified.py
python -m unittest -v test_bombe_public_simplified.py test_bombe_student.py
python bombe_starter_simplified.py
```

Python 3.10+; standard library only. Keep all three Enigma/Phase 2 Python files in the same folder.
