import os

_TAB = bytes([0 if c in (46, 83, 69) else (1 if c == 35 else c) for c in range(256)])


def solve_one(rows, R, C):
    W = C + 1
    raw = bytearray(b"#" * W)
    for row in rows:
        raw += b"#"
        raw += row
    raw += b"#" * W
    grid = bytes(raw).translate(_TAB)
    s = raw.find(b"S")
    e = raw.find(b"E")
    N = (R + 2) * W
    df = [-1] * N
    db = [-1] * N
    qf = [s]
    qb = [e]
    df[s] = 0
    db[e] = 0
    hf = 0
    hb = 0
    g = grid
    while hf < len(qf) and hb < len(qb):
        if len(qf) - hf <= len(qb) - hb:
            end = len(qf)
            while hf < end:
                u = qf[hf]
                hf += 1
                d = df[u] + 1
                v = u - 1
                if not g[v] and df[v] < 0:
                    df[v] = d
                    if db[v] >= 0:
                        return d + db[v]
                    qf.append(v)
                v = u + 1
                if not g[v] and df[v] < 0:
                    df[v] = d
                    if db[v] >= 0:
                        return d + db[v]
                    qf.append(v)
                v = u - W
                if not g[v] and df[v] < 0:
                    df[v] = d
                    if db[v] >= 0:
                        return d + db[v]
                    qf.append(v)
                v = u + W
                if not g[v] and df[v] < 0:
                    df[v] = d
                    if db[v] >= 0:
                        return d + db[v]
                    qf.append(v)
        else:
            end = len(qb)
            while hb < end:
                u = qb[hb]
                hb += 1
                d = db[u] + 1
                v = u - 1
                if not g[v] and db[v] < 0:
                    db[v] = d
                    if df[v] >= 0:
                        return d + df[v]
                    qb.append(v)
                v = u + 1
                if not g[v] and db[v] < 0:
                    db[v] = d
                    if df[v] >= 0:
                        return d + df[v]
                    qb.append(v)
                v = u - W
                if not g[v] and db[v] < 0:
                    db[v] = d
                    if df[v] >= 0:
                        return d + df[v]
                    qb.append(v)
                v = u + W
                if not g[v] and db[v] < 0:
                    db[v] = d
                    if df[v] >= 0:
                        return d + df[v]
                    qb.append(v)
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read().split(b"\n")
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        R, C = map(int, data[idx].split())
        idx += 1
        rows = data[idx:idx + R]
        idx += R
        out.append(str(solve_one(rows, R, C)))
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
