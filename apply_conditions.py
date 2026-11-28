#!/usr/bin/env python3
import json, re
from pathlib import Path
MAP = {
    "B1_Symmetry": "b1_symmetry",
    "B1_FieldForm": "b1_field_form",
    "B2_Multiplier": "b2_multiplier",
    "B3_CellBounds": "b3_cell_bounds",
    "B3_TreeCondition": "b3_tree_condition",
    "B4_NormBounds": "b4_norm_bounds",
    "B4_AdjointBounds": "b4_adjoint_bounds",
    "B4_Signs_Weights": "b4_signs_weights",
}
conds = json.loads(Path("conditions.json").read_text(encoding="utf-8"))
src = Path("verify_certificate.py").read_text(encoding="utf-8")
n = 0
for cid, fn in MAP.items():
    body = conds.get(cid, "").strip()
    if not body:
        continue
    indented = "\n".join("    " + line.strip() for line in body.split("\n"))
    pat = rf"(def {fn}\(cert\):\n)(.*?)(\n\ndef )"
    new = re.sub(pat, rf"\g<1>{indented}\g<3>", src, count=1, flags=re.DOTALL)
    if new == src:
        print(f"WARN: {fn} ({cid}) not patched")
    else:
        src = new
        n += 1
        print(f"patched {fn} from {cid}")
Path("verify_certificate.py").write_text(src, encoding="utf-8")
print(f"\npatched {n} of 8")
