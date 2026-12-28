import sys, os, glob

def solve_one(U, raw):
    full = (1 << U) - 1
    seen = set(); sets = []; union = 0
    for s in raw:
        if s and s not in seen:
            seen.add(s); sets.append(s); union |= s
    if union != full:
        return -1
    sets.sort(key=lambda s: -s.bit_count())
    kept = []
    for s in sets:
        for k in kept:
            if s | k == k:
                break
        else:
            kept.append(s)
    sets = kept
    # greedy upper bound, several scorings
    best = 10 ** 9
    for mode in range(6):
        uncovered = full; cnt = 0; pool = sets[:]
        while uncovered:
            if mode == 0:
                s = max(pool, key=lambda x: (x & uncovered).bit_count())
            elif mode == 1:
                s = max(pool, key=lambda x: (x & uncovered).bit_count() * 64 - x.bit_count())
            elif mode == 2:
                s = max(pool, key=lambda x: (x & uncovered).bit_count() / (1 + (x & ~uncovered).bit_count()))
            elif mode == 3:
                s = max(pool, key=lambda x: (x & uncovered).bit_count() ** 2 / x.bit_count())
            elif mode == 4:
                s = max(pool, key=lambda x: (x & uncovered).bit_count() * 64 + x.bit_count())
            else:
                s = min(pool, key=lambda x: (-(x & uncovered).bit_count(), x.bit_count()))
            if not (s & uncovered):
                break
            uncovered &= ~s; cnt += 1; pool.remove(s)
        else:
            if cnt < best:
                best = cnt
    elem_sets = [[] for _ in range(U)]
    for s in sets:
        m = s
        while m:
            b = m & -m; elem_sets[b.bit_length() - 1].append(s); m ^= b
    # kill mask per element: union of sets covering it
    kill = [0] * U
    for e in range(U):
        k = 0
        for s in elem_sets[e]:
            k |= s
        kill[e] = k
    freq_order = sorted(range(U), key=lambda e: len(elem_sets[e]))

    def lower_bound(uncovered):
        v = lb_cache.get(uncovered)
        if v is not None:
            return v
        uc = uncovered.bit_count()
        mg = 0
        for s in sets:
            if s.bit_count() <= mg:
                break
            g = (s & uncovered).bit_count()
            if g > mg:
                mg = g
        lb = (uc + mg - 1) // mg
        # packing bound, two element orders
        for order in (freq_order, None):
            rest = uncovered; pack = 0
            if order is None:
                while rest:
                    b = rest & -rest; e = b.bit_length() - 1; pack += 1
                    rest &= ~kill[e]
            else:
                for e in order:
                    if rest >> e & 1:
                        pack += 1; rest &= ~kill[e]
                        if not rest:
                            break
            if pack > lb:
                lb = pack
        lb_cache[uncovered] = lb
        return lb

    lb_cache = {}
    lb0 = lower_bound(full)
    if lb0 >= best:
        return best
    failed = {}
    sys.setrecursionlimit(10000)

    def can(uncovered, k):
        if not uncovered:
            return True
        if k == 0:
            return False
        if failed.get(uncovered, -1) >= k:
            return False
        if lower_bound(uncovered) > k:
            if k > failed.get(uncovered, -1): failed[uncovered] = k
            return False
        # branch element: fewest covering sets
        chosen_opts = None
        m = uncovered
        while m:
            b = m & -m; e = b.bit_length() - 1; m ^= b
            opts = elem_sets[e]
            if chosen_opts is None or len(opts) < len(chosen_opts):
                chosen_opts = opts
                if len(opts) <= 2:
                    break
        # options by gain desc, drop dominated (w.r.t. uncovered)
        opts = sorted(chosen_opts, key=lambda s: -(s & uncovered).bit_count())
        pruned = []
        for s in opts:
            su = s & uncovered
            if any(su | (p & uncovered) == (p & uncovered) for p in pruned):
                continue
            pruned.append(s)
        for s in pruned:
            if can(uncovered & ~s, k - 1):
                return True
        if k > failed.get(uncovered, -1): failed[uncovered] = k
        return False

    for k in range(lb0, best):
        if can(full, k):
            return k
    return best

def main():
    inp = sorted(glob.glob('/input/*.in'))
    if inp:
        path = inp[0]
        data = list(map(int, open(path).read().split()))
        outpath = '/output/' + os.path.basename(path)[:-3] + '.out'
    else:
        data = list(map(int, sys.stdin.read().split()))
        outpath = None
    it = iter(data); T = next(it, 0); ans = []
    for _ in range(T):
        U = next(it); M = next(it); raw = []
        for _ in range(M):
            k = next(it); s = 0
            for _ in range(k):
                s |= 1 << next(it)
            raw.append(s)
        ans.append(str(solve_one(U, raw)))
    text = '\n'.join(ans) + ('\n' if ans else '')
    if outpath:
        os.makedirs('/output', exist_ok=True)
        open(outpath, 'w').write(text)
    else:
        sys.stdout.write(text)

if __name__ == '__main__':
    main()
