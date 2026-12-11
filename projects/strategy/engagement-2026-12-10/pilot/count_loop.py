# Count-yourself loop: n -> digit i of next = how many times digit i appears in n. Base b, b-digit strings (leading zeros allowed).
# Exact share of all b^b starting strings by where they end, using compositions (the next step depends only on digit counts).
import sys, math, collections, itertools
def comps(n, k):
    for c in itertools.combinations(range(n + k - 1), k - 1):
        prev = -1; out = []
        for x in c: out.append(x - prev - 1); prev = x
        out.append(n + k - 1 - prev - 1); yield tuple(out)
for b in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    total = b ** b
    def step(s):  # s: tuple of digits -> tuple of counts, or None if a count reaches b
        c = [0] * b
        for d in s: c[d] += 1
        return None if max(c) >= b else tuple(c)
    memo = {}
    def fate(s):
        seen = []; cur = s
        while cur is not None and cur not in memo and cur not in seen:
            seen.append(cur); cur = step(cur)
        if cur is None: res = ('breaks', None)
        elif cur in memo: res = memo[cur]
        else:
            i = seen.index(cur); cyc = seen[i:]
            res = ('fixed', ''.join(map(str, cyc[0]))) if len(cyc) == 1 else ('loop%d' % len(cyc), min(''.join(map(str, x)) for x in cyc))
        for x in seen: memo[x] = res
        return res
    share = collections.Counter()
    for c in comps(b, b):  # count vector of the start string; multinomial = how many strings share it
        w = math.factorial(b)
        for x in c: w //= math.factorial(x)
        nxt = None if max(c) >= b else c
        share[('breaks', None) if nxt is None else fate(nxt)] += w
    print('base', b, {f'{k[0]} {k[1] or ""}'.strip(): f'{100*v/total:.4f}%' for k, v in share.most_common()})
