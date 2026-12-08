"""Validate the data against ontology/shapes.ttl with pySHACL.

  pip install pyshacl
  python3 test/run_shacl.py

Expects the shipped data to conform and each broken example in
test/bad-test-data.ttl to be reported.
"""
import sys
from rdflib import Graph
from pyshacl import validate

ROOT = __file__.rsplit("/test/", 1)[0] if "/test/" in __file__ else "."
shapes = Graph().parse(f"{ROOT}/ontology/shapes.ttl")
onto = Graph().parse(f"{ROOT}/ontology/imagery.ttl")


def run(data_files):
    data = Graph()
    for f in data_files:
        data.parse(f)
    conforms, report, text = validate(data, shacl_graph=shapes, ont_graph=onto, inference="rdfs",
                                      advanced=True, allow_warnings=False)
    return conforms, report, text


failed = False
for label, files, expect in [
    ("data/imagery-data.ttl", [f"{ROOT}/data/imagery-data.ttl"], True),
    ("test/example-test-data.ttl", [f"{ROOT}/test/example-test-data.ttl"], True),
]:
    ok, _, text = run(files)
    status = "PASS" if ok == expect else "FAIL"
    failed |= ok != expect
    print(f"{status}  {label}  conforms={ok}")
    if ok != expect:
        print(text[:3000])

ok, report, text = run([f"{ROOT}/test/bad-test-data.ttl"])
msgs = [str(o) for o in report.objects(None, __import__("rdflib").SH.resultMessage)]
want = ["(N1)", "(N2)", "(N3)", "(N4)"]
for w in want:
    hit = any(w in m for m in msgs)
    failed |= not hit
    print(f"{'PASS' if hit else 'FAIL'}  bad-test-data caught {w}")
sys.exit(1 if failed else 0)
