# Stable Wall

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green) ![Rating](https://img.shields.io/badge/Rating-*800-blue) ![Contest](https://img.shields.io/badge/Contest-Codeforces%20Round%201143%20(Div.%203)-orange)

## Problem

B. Stable Wall
 **time limit per test:** 1 second
 **memory limit per test:** 256 megabytes

Rudolph the reindeer is building a wall of width $m$ using $n$ layers of ice bricks. Each layer is a string of $m$ characters: '#' is a brick, and '.' is an empty cell.

You may stack the layers in any order, using each layer exactly once. A layer cannot be shifted, rotated, or flipped: its cell $j$ always stays in column $j$. Empty layers and equal layers are allowed.

The wall is stable if every brick outside the bottom layer has a brick directly below it. Can you build a stable wall?

Input

Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.

The first line of each test case contains two integers $n$ and $m$ ($1 \le n,m \le 100$) — the number of layers and the width of the wall.

The next $n$ lines contain strings $s_1,s_2,\ldots,s_n$, each of length $m$ and consisting only of '#' and '.'. These strings describe the layers. Empty layers and equal layers are allowed.

It is guaranteed that the sum of $n\cdot m$ over all test cases does not exceed $2\cdot 10^5$.

Output

For each test case, print "YES" if a stable wall can be built, and "NO" otherwise.

You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Example
input
```
7
4 4
#..#
####
...#
#..#
2 2
#.
.#
1 3
...
4 1
#
.
#
.
3 3
##.
#..
.##
3 2
#.
##
..
2 3
##.
..#
```
output
```
YES
NO
YES
YES
NO
YES
NO
```
Note

In the first test case, one possible order from top to bottom is "...#", "#..#", "#..#", "####".

In the second test case, either order leaves the brick in the top layer without a brick directly below it.

In the third test case, the single empty layer forms a stable wall.

## Solution

**Language:** Python  
**Runtime:** 62 ms  
**Memory:** 2300 KB  
**Submitted:** 2027-01-01T13:22:39.490Z  

```py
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
```

---

[View on Codeforces](https://codeforces.com/problemset/status?my=on)