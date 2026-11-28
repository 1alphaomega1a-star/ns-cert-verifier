#!/usr/bin/env python3
import json, shutil, sys
if len(sys.argv) != 2: sys.exit("usage: failure_probe.py <genuine>")
shutil.copy(sys.argv[1], "corrupted.json")
with open("corrupted.json") as f: c = json.load(f)
c["residual_norm"] = "[-1e9, 1e9]"                 # structural only
c["M"]             = "[-2.0, -1.0]"                # B2 must FAIL (M not > 0)
c["w"]             = "[0.5, 0.5]"                  # B4 signs must FAIL (w != w*)
c["cells"][0]["value"] = "[2.0, 3.0]"              # B3 cells must FAIL (value > upper)
c["adjoint_fields"][0]["n_psi"] = "[99.0, 99.0]"   # B4 adjoint must FAIL
with open("corrupted.json","w") as f: json.dump(c, f, indent=2)
print("Wrote corrupted.json (M, w, cell, adjoint corrupted)")
