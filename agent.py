import json
import sys

def budget(job):
    limit = job.get("budget")
    if type(limit) is not int or not 0 <= limit <= 1000:
        raise ValueError("Budget must be an integer from 0 to 1000")
    return limit

def solve(job):
    if not isinstance(job, dict):
        raise ValueError("Expected a JSON object")
    budget(job)
    return run(job)

def run(job):
    worlds = job.get("worlds")
    observed = job.get("observations")
    if not isinstance(worlds, dict) or not 1 <= len(worlds) <= 500:
        raise ValueError("Expected 1 to 500 candidate worlds")
    if not isinstance(observed, str) or not 1 <= len(observed) <= 128 or set(observed)-set("01"):
        raise ValueError("Expected 1 to 128 binary observations")
    if any(not isinstance(v,str) or len(v)!=len(observed) or set(v)-set("01") for v in worlds.values()):
        raise ValueError("World signatures must match observation width")
    candidates = sorted(worlds)
    trace = []
    while len(candidates) > 1:
        if len(trace) == budget(job):
            return {"status":"budget","candidates":candidates,"trace":trace}
        def balance(index):
            ones = sum(worlds[w][index]=="1" for w in candidates)
            return min(ones,len(candidates)-ones)
        probe = max(range(len(observed)), key=balance)
        if balance(probe)==0:
            return {"status":"ambiguous","candidates":candidates,"trace":trace}
        value = observed[probe]
        candidates = [w for w in candidates if worlds[w][probe]==value]
        trace.append({"probe":probe,"observed":value,"remaining":len(candidates)})
    return {"status":"identified","candidates":candidates,"trace":trace}

if __name__ == "__main__":
    try:
        raw=sys.stdin.buffer.read(65537)
        if len(raw)>65536:
            raise ValueError("Request exceeds 64 KiB")
        print(json.dumps(solve(json.loads(raw))))
    except (ValueError,RecursionError) as exc:
        print(json.dumps({"error":str(exc)}),file=sys.stderr)
        sys.exit(2)
