import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        a = int(input_data[idx])
        d = int(input_data[idx + 1])
        l = int(input_data[idx + 2])
        r = int(input_data[idx + 3])
        k = int(input_data[idx + 4])
        idx += 5
        
        cur = a
        for i in range(k):
            if l <= cur <= r:
                cur = r + 1
            if i < k - 1:
                cur += d
                
        out.append(str(cur))
        
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    solve()