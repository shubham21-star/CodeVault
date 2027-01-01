import sys

def solve():
    data = sys.stdin.read().split()
    t = int(data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        n = int(data[idx])
        m = int(data[idx + 1])
        idx += 2
        
        layers = data[idx : idx + n]
        idx += n
        
        # Sort by brick count descending (bottom to top)
        layers.sort(key=lambda s: s.count('#'), reverse=True)
        
        ok = True
        for i in range(1, n):
            below = layers[i - 1]
            above = layers[i]
            # Every brick in 'above' must have a brick in 'below'
            for j in range(m):
                if above[j] == '#' and below[j] == '.':
                    ok = False
                    break
            if not ok:
                break
                
        out.append("YES" if ok else "NO")
        
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    solve()