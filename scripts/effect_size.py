"""Cohen's d (pooled SD) and Hedges' g for two independent groups."""
import argparse, math


def d(m1, s1, n1, m2, s2, n2):
    sp = math.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / (n1 + n2 - 2))
    dd = (m1 - m2) / sp
    g = dd * (1 - 3 / (4 * (n1 + n2) - 9))
    return sp, dd, g


def label(x):
    x = abs(x)
    return "negligible" if x < 0.2 else "small" if x < 0.5 else "medium" if x < 0.8 else "large"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ("m1", "s1", "m2", "s2"):
        ap.add_argument("--" + k, type=float)
    ap.add_argument("--n1", type=int); ap.add_argument("--n2", type=int)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        sp, dd, g = d(52, 5, 30, 50, 6, 30)
        assert abs(sp - 5.5227) < 1e-3 and abs(dd - 0.3621) < 1e-3
        print(f"selftest ok: d = {dd:.3f} ({label(dd)})"); return
    if None in (a.m1, a.s1, a.n1, a.m2, a.s2, a.n2):
        ap.error("give --m1 --s1 --n1 --m2 --s2 --n2 (or --selftest)")
    sp, dd, g = d(a.m1, a.s1, a.n1, a.m2, a.s2, a.n2)
    print(f"Pooled SD = {sp:.4g}; Cohen's d = {dd:.3f} ({label(dd)}); Hedges' g = {g:.3f}")
    print("Rough labels only — judge importance in real units and context.")


if __name__ == "__main__":
    main()
