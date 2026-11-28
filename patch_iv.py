import sys
code = open("verify_certificate.py", encoding="utf-8").read()
if "class Iv:" in code:
    print("Iv already present"); sys.exit(0)
start = code.find("try:\n    from flint")
if start < 0:
    print("try block not found"); sys.exit(1)
end = code.find("\n", code.find("HAVE_FLINT = False", start))
if end < 0:
    print("end of block not found"); sys.exit(1)
before = code[:start].rstrip() + "\n"
after  = code[end+1:].lstrip("\n")

new = """try:
    from flint import arb as _arb_raw, ctx
    HAVE_FLINT = True
except ImportError:
    _arb_raw = None
    HAVE_FLINT = False

if HAVE_FLINT:
    class Iv:
        __slots__ = ("lo", "hi")
        def __init__(self, lo, hi=None):
            if isinstance(lo, Iv):
                self.lo = lo.lo; self.hi = lo.hi; return
            if isinstance(lo, _arb_raw):
                self.lo = lo; self.hi = lo; return
            if hi is None:
                if isinstance(lo, str):
                    s = lo.strip()
                    if s.startswith("[") and s.endswith("]"):
                        p = s[1:-1].split(",")
                        self.lo = _arb_raw(p[0].strip())
                        self.hi = _arb_raw(p[1].strip())
                    else:
                        a = _arb_raw(s); self.lo = a; self.hi = a
                else:
                    a = _arb_raw(str(lo)); self.lo = a; self.hi = a
            else:
                self.lo = lo if isinstance(lo, _arb_raw) else _arb_raw(str(lo))
                self.hi = hi if isinstance(hi, _arb_raw) else _arb_raw(str(hi))
        def __lt__(self, o): o = iv(o); return self.hi < o.lo
        def __le__(self, o): o = iv(o); return self.hi <= o.lo
        def __gt__(self, o): o = iv(o); return self.lo > o.hi
        def __ge__(self, o): o = iv(o); return self.lo >= o.hi
        def __eq__(self, o):
            try: o = iv(o)
            except Exception: return False
            return self.lo == o.lo and self.hi == o.hi
        def __ne__(self, o): return not self.__eq__(o)
        def __add__(self, o):
            o = iv(o); return Iv(self.lo + o.lo, self.hi + o.hi)
        def __radd__(self, o): return self.__add__(o)
        def __mul__(self, o):
            o = iv(o)
            c = [self.lo*o.lo, self.lo*o.hi, self.hi*o.lo, self.hi*o.hi]
            return Iv(min(c), max(c))
        def __rmul__(self, o): return self.__mul__(o)
        def sqrt(self): return Iv(self.lo.sqrt(), self.hi.sqrt())
        def __repr__(self): return "[%s, %s]" % (self.lo, self.hi)
    def arb(x):
        return x if isinstance(x, Iv) else Iv(x)
    def iv(x):
        return x if isinstance(x, Iv) else Iv(x)
else:
    def arb(x): raise RuntimeError("python-flint not installed")
    def iv(x): raise RuntimeError("python-flint not installed")"""

open("verify_certificate.py", "w", encoding="utf-8").write(before + new + "\n" + after)
print("Iv wrapper inserted")
