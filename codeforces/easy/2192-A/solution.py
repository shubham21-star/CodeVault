import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        n = int(data[idx])
        s = data[idx + 1]
        idx += 2
        
        transitions = 0
        for i in range(n):
            if s[i] != s[(i + 1) % n]:
                transitions += 1
        
        if transitions == 0:
            out.append("1")
        else:
            out.append(str(min(n, transitions + 1)))
            
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    solve()