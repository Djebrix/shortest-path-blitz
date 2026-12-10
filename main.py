import os
from heapq import heappush, heappop


def main():
    in_path = os.environ.get("INPUT_FILE")
    out_path = os.environ.get("OUTPUT_FILE")
    if not in_path:
        for name in os.listdir("/input"):
            in_path = "/input/" + name
            break
    if not out_path:
        base = os.path.basename(in_path)
        if base.endswith(".in"):
            base = base[:-3] + ".out"
        else:
            base = base + ".out"
        out_path = "/output/" + base
        os.makedirs("/output", exist_ok=True)
    else:
        d = os.path.dirname(out_path)
        if d:
            os.makedirs(d, exist_ok=True)

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((v, w))

    # Group queries by source, then by target (dedupes repeated pairs).
    by_src = {}
    for qi in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        tgt = by_src.get(s)
        if tgt is None:
            by_src[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    tgt_mark = [0] * n
    mark = 0
    push = heappush
    pop = heappop

    for s, tmap in by_src.items():
        # s == t answers are 0 without any search.
        same = tmap.pop(s, None)
        if same is not None:
            for qi in same:
                ans[qi] = 0
        if not tmap:
            continue
        mark += 1
        remaining = len(tmap)
        for t in tmap:
            tgt_mark[t] = mark
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if seen[u] != mark or d != dist[u]:
                continue
            if tgt_mark[u] == mark:
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, qidxs in tmap.items():
            if seen[t] == mark:
                dt = dist[t]
                for qi in qidxs:
                    ans[qi] = dt

    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
