import sys

def solve():
    data = sys.stdin.read().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(data[idx])
        idx += 1
        a = list(map(int, data[idx:idx + n]))
        idx += n

        best = max(a[0] - 1, a[-1] - 1)
        for i in range(1, n - 1):
            if a[i] - 2 > best:
                best = a[i] - 2

        out.append(str(best))

    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    solve()