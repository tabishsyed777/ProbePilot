import json
import subprocess
import sys
import unittest
from pathlib import Path
from agent import solve

class AgentTests(unittest.TestCase):
    job=json.loads(Path(__file__).with_name("example.json").read_text())
    def test_truth_and_budget(self):
        for i in range(32):
            worlds={str(j):format(j,"05b") for j in range(32)}
            out=solve(dict(worlds=worlds, observations=worlds[str(i)],budget=5))
            self.assertEqual(out["candidates"],[str(i)])
            self.assertEqual(len(out["trace"]),5)
    def test_ambiguous(self):
        self.assertEqual(solve(dict(worlds={"a":"1","b":"1"},observations="1",budget=2))["status"],"ambiguous")
    def test_budget(self):
        self.assertEqual(solve(dict(self.job,budget=0))["status"],"budget")
    def test_bad_signature(self):
        with self.assertRaises(ValueError): solve(dict(self.job,worlds={"x":"bad"}))

    def test_invalid_budget(self):
        for n in [-1,True,1001,"3"]:
            with self.assertRaises(ValueError): solve(dict(self.job,budget=n))
    def test_repeatable(self):
        self.assertEqual(solve(self.job),solve(self.job))
    def cli(self,data):
        return subprocess.run([sys.executable,str(Path(__file__).with_name("agent.py"))],input=data,capture_output=True,text=True)
    def test_cli(self):
        result=self.cli(json.dumps(self.job))
        self.assertEqual(result.returncode,0)
        self.assertEqual(json.loads(result.stdout),solve(self.job))
    def test_cli_errors(self):
        for data in ["{","[]"," "*65537]:
            result=self.cli(data)
            self.assertEqual(result.returncode,2)
            self.assertIn("error",json.loads(result.stderr))
