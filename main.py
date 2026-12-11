import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    stem = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as fh:
        it = map(int, fh.read().split())
    n = next(it)
    next(it)  # m: the remaining triples are exactly the edges
    # Pack each non-loop edge into one int (u, v < 50000 < 2**16), so
    # sorting the plain int list orders edges by weight, then endpoints.
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it) if u != v]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for key in edges:
        ru = (key >> 16) & 65535
        rv = key & 65535
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += key >> 32
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
