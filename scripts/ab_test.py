"""Compare two conversion rates: difference with confidence interval and two-sided p-value."""
import argparse, math
from statistics import NormalDist


def ab(xa, na, xb, nb, level=0.95):
    pa, pb = xa / na, xb / nb
    diff = pb - pa
    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    z = NormalDist().inv_cdf(1 - (1 - level) / 2)
    pooled = (xa + xb) / (na + nb)
    se0 = math.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    zstat = diff / se0 if se0 else 0.0
    p = 2 * (1 - NormalDist().cdf(abs(zstat)))
    return pa, pb, diff, diff - z * se, diff + z * se, p


def frac(s):
    x, n = s.split("/")
    return int(x), int(n)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--a", help="conversions/visitors for A, e.g. 120/2400")
    ap.add_argument("--b", help="conversions/visitors for B")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        pa, pb, diff, lo, hi, p = ab(120, 2400, 150, 2380)
        assert abs(pa - 0.05) < 1e-9 and abs(diff - 0.01303) < 1e-4
        assert 0.0 < p < 0.1
        print(f"selftest ok: diff = {diff*100:.2f} pts, p = {p:.3f}"); return
    if not (a.a and a.b):
        ap.error("give --a and --b as conversions/visitors (or --selftest)")
    xa, na = frac(a.a); xb, nb = frac(a.b)
    pa, pb, diff, lo, hi, p = ab(xa, na, xb, nb)
    print(f"A: {pa*100:.2f}%  B: {pb*100:.2f}%  difference: {diff*100:+.2f} percentage points")
    print(f"95% CI for difference: {lo*100:+.2f} to {hi*100:+.2f} points; p = {p:.4f}")
    print("Decide sample size in advance; don't stop the test early because p dipped below 0.05.")


if __name__ == "__main__":
    main()
