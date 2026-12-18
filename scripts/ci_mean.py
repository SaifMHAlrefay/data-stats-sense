"""Mean with a t-based 95% (or other) confidence interval from n, mean and standard deviation."""
import argparse, math
from statistics import NormalDist


def t_quantile(p, df):
    """Student t quantile via a Cornish-Fisher expansion (accurate to ~1e-3 for df >= 3)."""
    z = NormalDist().inv_cdf(p)
    g1 = (z**3 + z) / 4
    g2 = (5*z**5 + 16*z**3 + 3*z) / 96
    g3 = (3*z**7 + 19*z**5 + 17*z**3 - 15*z) / 384
    g4 = (79*z**9 + 776*z**7 + 1482*z**5 - 1920*z**3 - 945*z) / 92160
    return z + g1/df + g2/df**2 + g3/df**3 + g4/df**4


def ci(n, mean, sd, level=0.95):
    se = sd / math.sqrt(n)
    t = t_quantile(1 - (1 - level) / 2, n - 1)
    return se, t, mean - t * se, mean + t * se


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int); ap.add_argument("--mean", type=float); ap.add_argument("--sd", type=float)
    ap.add_argument("--level", type=float, default=0.95)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        se, t, lo, hi = ci(25, 50, 5)
        assert abs(t - 2.064) < 0.002 and abs(lo - 47.94) < 0.01 and abs(hi - 52.06) < 0.01
        print(f"selftest ok: 95% CI {lo:.2f} to {hi:.2f} (t={t:.3f})"); return
    if None in (a.n, a.mean, a.sd) or a.n < 2:
        ap.error("give --n (>=2), --mean and --sd (or --selftest)")
    se, t, lo, hi = ci(a.n, a.mean, a.sd, a.level)
    print(f"SE = {se:.4g}; t({a.n-1}) = {t:.3f}; {int(a.level*100)}% CI = {lo:.4g} to {hi:.4g}")


if __name__ == "__main__":
    main()
