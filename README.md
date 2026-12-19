# ProbePilot

Identify a hidden candidate by choosing which yes/no question to ask next. Each candidate predicts a binary answer for every probe. ProbePilot picks the question that splits the remaining candidates as evenly as possible, observes one bit and repeats with the survivors.

## Try the three-candidate example

From the repository root with Python 3.12 or 3.13:

```sh
python3 agent.py < example.json
```

The [example](example.json) gives the candidates `amber=001`, `blue=101` and `cyan=110`. The simulated observation string is `101`. With a budget of two probes, the run proceeds as follows.

| Probe index | Observed bit | Surviving candidates |
| --- | --- | --- |
| 0 | 1 | blue, cyan |
| 1 | 0 | blue |

The response reports `"status": "identified"` and `"candidates": ["blue"]`. Its trace records the probe index, observed bit and survivor count at each step. With a budget of one, it returns both remaining candidates.

## Define a probe problem

| Input field | Meaning |
| --- | --- |
| `worlds` | Map 1–500 candidate names to equal-length binary signatures. Each bit position represents one available probe. |
| `observations` | A string of 1–128 bits, the same width as every signature. The simulator reads the bit at the chosen index. |
| `budget` | Integer from 0 to 1,000. Each observation costs one unit. |

The [selection rule](agent.py) maximizes the size of the smaller group after a split. Ties go to the lowest probe index. The model assumes the true candidate is in the catalog. A unique survivor gives `identified`, exhausting the allowance with several survivors gives `budget`, and indistinguishable signatures with budget left give `ambiguous`.

## Run the tests

```sh
python3 -m unittest -v
```

The [suite](test_agent.py) identifies each of 32 five-bit candidates within five probes and checks duplicate signatures, invalid inputs, budget limits and CLI behavior. The project uses only the standard library. The CLI accepts one JSON request up to 64 KiB and returns invalid-input errors as JSON on standard error with exit code 2.

---

## Architecture & Repository Map

```mermaid
flowchart TD
    root["ProbePilot"]
    root --> n0["agent.py: Agent implementation"]
    root --> n1["example.json: Structured JSON data / confi"]
    root --> n2["test_agent.py: Automated test module"]
    root --> tests["Tests & Verification"]
```
