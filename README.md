# ProbePilot

Selects the binary probe that best splits the surviving hypotheses, observes its result, then replans. Assumes the true world is in the catalog. Identification means a unique survivor of the probes actually performed.

Runs offline with Python 3.12 or 3.13. From this folder:

```sh
python3 agent.py < example.json
python3 -m unittest -v
```

Each observation or move attempt consumes one budget unit. The output includes a decision trace. The process accepts one JSON request and exits; invalid requests produce JSON on stderr and exit code 2.
