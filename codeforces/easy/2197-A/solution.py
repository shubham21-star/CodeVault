import sys

def digit_sum(n):
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s

def solve():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        x = int(data[i])
        count = 0
        for y in range(x, x + 101):
            if y - digit_sum(y) == x:
                count += 1
        out.append(str(count))
    print("\n".join(out))

if __name__ == "__main__":
    solve()