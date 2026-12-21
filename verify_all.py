import random
from fractions import Fraction
rng = random.Random(20125)
for _ in range(5000):
    f1 = Fraction(rng.randint(1, 90), 100); f2 = Fraction(rng.randint(1, 90), 100)
    assert f1 * f2 < f1 and f1 * f2 < f2 and f1 - f1 * f2 == f1 * (1 - f2)
    lam = Fraction(rng.randint(1, 100), 1); s1 = Fraction(rng.randint(10, 70), 100); s2 = s1 + Fraction(rng.randint(1, 25), 100)
    assert lam * (1 - s1) - lam * (1 - s2) == lam * (s2 - s1) > 0
    p1 = Fraction(rng.randint(1, 50), 10000); p0 = p1 + Fraction(rng.randint(1, 100), 10000)
    L = Fraction(rng.randint(10000, 1000000), 1); C = Fraction(rng.randint(100, 50000), 1)
    assert ((p0 - p1) * L - C > 0) == (C < (p0 - p1) * L)
assert Fraction(1, 10) * Fraction(1, 20) == Fraction(1, 200) < Fraction(1, 20)
print("HLTH-20125 VERIFY_ALL_PASS (5000 trials)")
