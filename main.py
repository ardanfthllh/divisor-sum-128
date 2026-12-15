import os
from math import gcd, isqrt

S = bytearray(b"\1") * 1000
P = []
for i in range(2, 1000):
    if S[i]:
        P.append(i)
        S[i * i:1000:i] = bytes(len(range(i * i, 1000, i)))


def prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if not a:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(64, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 64
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def fac(n, k, d):
    r = isqrt(n)
    if r * r == n:
        fac(r, k * 2, d)
    elif prime(n):
        d[n] = d.get(n, 0) + k
    else:
        f = rho(n)
        fac(f, k, d)
        fac(n // f, k, d)


def sigma(n):  # exact divisor sum
    if n < 2:
        return n
    m = n
    ans = 1
    for p in P:
        if p * p > m:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            ans *= (p ** (e + 1) - 1) // (p - 1)
            if m == 1:
                return ans
    if m > 1:
        d = {}
        fac(m, 1, d)
        for p, e in d.items():
            ans *= (p ** (e + 1) - 1) // (p - 1)
    return ans


def main():
    inp = os.environ.get("INPUT")
    out = os.environ.get("OUTPUT")
    if not inp:
        idir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
        name = sorted(f for f in os.listdir(idir) if f.endswith(".in"))[0]
        inp = os.path.join(idir, name)
        if not out:
            odir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
            out = os.path.join(odir, name[:-3] + ".out")
    data = open(inp, "rb").read().split()
    nums = [int(x) for x in data[1:1 + int(data[0])]] if data else []
    cache = {}
    lines = []
    for n in nums:
        v = cache.get(n)
        if v is None:
            v = cache[n] = sigma(n)
        lines.append(str(v))
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w") as f:
        f.write("\n".join(lines) + ("\n" if lines else ""))


if __name__ == "__main__":
    main()
