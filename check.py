"""Exact finite checks for Sections 2, 5, 7 and 12. Run with Python 3.10+."""
from fractions import Fraction as F
from random import Random

rng = Random(20261231)
if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")

# Independently encode a dyadic clock by assigning prefix-free low-bit classes.
classes = []
for i in range(16, 96):
    period = 2 ** (1 + ((i + 1)**2 - 1).bit_length())
    assert period < 2**i
    b = next(x for x in range(period)
             if all(x % m != a for m, a in classes))
    classes.append((period, b))


def symbol(t):
    for i, (m, a) in enumerate(classes, 16):
        if t % m == a:
            return (t >> i) & 1
    return 0


def decode(t):
    r = t % 65536
    for i, (m, a) in enumerate(classes, 16):
        offset = (a - r) % m
        assert offset < 4 * (i + 1)**2
        carry = (r + offset) >> i
        r += (symbol(t + offset) ^ carry) << i
        assert r == t % (1 << (i + 1))
    return r


for t in [0, -1] + [2**j - 3 for j in range(16, 97)] + [
        rng.randrange(-2**110, 2**110) for _ in range(1000)]:
    assert decode(t) == t % 2**96

pulses = set()
for k in range(1, 10001):
    j = k.bit_length() - 1
    h = 20 * (j + 1)
    residue = (1 + 2 * (k - 2**j)) << h
    assert (residue >> h) % 2 and residue < 2**(h+j+1)
    assert (h, residue) not in pulses
    pulses.add((h, residue))
    assert 2**h >= k**20
    assert 2**h % (1 << (((k+1)**6 - 1).bit_length())) == 0
    assert F(1, 8*k**20) - F(1, 8*(k+1)**20) >= F(1, 16*k**21)

# Test the recurrence independently of the asymptotic size required of A.
for A in (2, 17, 1000):
    for z in range(101):
        s = r = F(100 + z, 200*A)
        mu, lam, a, c = [r/2], [F(1)], [], []
        for j in range(50):
            a.append((2/s - F(1, 2)) // 1)
            t = 2/s - a[-1]
            c.append(-((-A*t) // 1))
            lam.append(s*lam[-1])
            mu.append(-t*mu[-1]/2)
            s = t/c[-1]
            assert F(1, 2*A) <= s <= F(1, A)
        assert 1 + 2*mu[1] == a[0]*mu[0]
        for j in range(49):
            assert 2*lam[j] == a[j]*lam[j+1] + c[j]*lam[j+2]
            assert 2*mu[j+2] == a[j+1]*mu[j+1] + c[j]*mu[j]

# Moving observations with different prefixes and one shared tail.
B, L, D = 10**9, 256, 100000
for j in range(1, 41):
    for _ in range(25):
        first, last = [[rng.randint(-D, D) for _ in range(j)] for _ in range(2)]
        tail = F(L*rng.randint(-D, D), B)
        def value(digits):
            v = tail
            for m in reversed(digits):
                v = (v + L*m)/B
            return v
        w0 = F(rng.randint(-400, 400), 100)
        w = w0/B**(j+1) + value(first)
        for m in first:
            w = B*w - L*m
            assert abs(w) <= 4
        for m in reversed(last):
            w = (w + L*m)/B
            assert abs(w) <= 4
        assert (w - value(last))*B**(j+1) == w0

for d in range(6, 10001):
    p = (d-4)//2
    m = (d+1+p)//(p+1)
    assert m == (4 if d in (6, 7, 9) else 3)
    assert d-m+1 <= m*p
print("Passed: 1083 clocks, 10000 pulses, 303 recurrences, 1000 words, 9995 dimensions.")
