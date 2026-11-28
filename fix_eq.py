code = open("verify_certificate.py", encoding="utf-8").read()
old = "return self.lo == o.lo and self.hi == o.hi"
new = "return float(self.lo) == float(o.lo) and float(self.hi) == float(o.hi)"
if old not in code and new not in code:
    print("ERROR: the expected line was not found")
elif new in code:
    print("Already patched")
else:
    code = code.replace(old, new)
    open("verify_certificate.py", "w", encoding="utf-8").write(code)
    print("Patched __eq__ to float-based comparison")
