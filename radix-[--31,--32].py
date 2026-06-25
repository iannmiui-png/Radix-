import math

def S_orig(c):
    i = ord(c) - 65
    if i < 1:
        return (i, i+1)
    return (1, 9999)

def refine(word, radix):
    lo, hi = 0.0, float(radix)
    for c in word:
        a, b = S_orig(c)
        w = hi - lo
        lo = lo + w * (a / 9999)
        hi = lo + w * ((b - a) / 9999)
    return lo, hi

def sig(x):
    return int((x - math.floor(x)) * 1e13 + 0.5)

def analyze(word):
    print("WORD:", word)
    print()

    radices = [
        19683,
        9999,
        999,
        41,
        27,
        9,
        1
    ]

    for r in radices:
        lo, hi = refine(word, r)
        print(f"radix-{r}:")
        print("  lo:", lo)
        print("  hi:", hi)
        print("  f(lo):", sig(lo))
        print("  f(hi):", sig(hi))
        print()

analyze("!")
