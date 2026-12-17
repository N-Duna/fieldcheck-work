# Lab 1: review of the ad hoc script

## Run evidence

- Python version and working directory: 3.10.14: c:/Users/duna_ne/Training_SE_scientist/research-software-participant-kit/fieldcheck-work/analysis.py
- Exact command and input:
- Observed output or full error: 
- a 0.49999999999999994 b -0.49999999999999994 c 0.0 d 1.0 e nan f nan g 0.6000000000000001 h -0.49999999999999994 total: 8 valid: 5 mean: 0.18333333333333335
- Expected result, using the exercise rules:
- e,f,g,h should be nan
- Does a second person reproduce this observation?

## Issue inventory

Record at least four issues: at least one correctness defect and at least two
issues affecting maintainability, reproducibility, usability, or testability.
Distinguish an observed failure from a risk you found by reading the code.

| Issue                                      | Evidence (line, command, or output) | Consequence for a user or maintainer | Priority and reason   | Proposed improvement       |
| ------------------------------------------ | ----------------------------------- | ------------------------------------ | --------------------- | -------------------------- |
| Quality is not checked &                   | Output row g & h                    |                                      | high, invalid results |                            |
| quality coded unintuitively                |                                     |                                      |                       | rename column              |
| no check for red & nir range               |                                     |                                      |                       |                            |
| quality check and calculation in same loop |                                     |                                      |                       | add to quality flag before |

## Next steps

- Which issue would you address first, and why?
- Which change reorganizes the code without changing its calculation?
- What evidence would demonstrate that a later improvement works?
