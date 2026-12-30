# Friendly Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green) ![Rating](https://img.shields.io/badge/Rating-*800-blue) ![Contest](https://img.shields.io/badge/Contest-Codeforces%20Round%201079%20(Div.%202)-orange)

## Problem

A. Friendly Numbers
 **time limit per test:** 1 second
 **memory limit per test:** 256 megabytes

For an integer $x$, we call another integer $y$ friendly if the following condition holds:

- $y - d(y) = x$, where $d(y)$ is the sum of the digits of $y$.

For a given integer $x$, determine how many friendly numbers it has.

Input

Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 500$). The description of the test cases follows.

Each test case consists of a single line containing one integer $x$ ($1 \le x \le 10^{9}$).

Output

For each test case, output one integer — the answer to the problem.

Example
input
```
3
1
18
998244360
```
output
```
0
10
10
```
Note

The number $1$ does not have any friendly numbers.

The number $18$ has $10$ friendly numbers: These are all the numbers from $20$ to $29$. For example, $20 - d(20) = 20 - 2 = 18$.

The number $998\,244\,360$ has $10$ friendly numbers:

- $998\,244\,400$
- $998\,244\,401$
- $998\,244\,402$
- $998\,244\,403$
- $998\,244\,404$
- $998\,244\,405$
- $998\,244\,406$
- $998\,244\,407$
- $998\,244\,408$
- $998\,244\,409$

## Solution

**Language:** Python  
**Runtime:** 93 ms  
**Memory:** 0 KB  
**Submitted:** 2026-12-30T16:24:22.071Z  

```py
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
```

---

[View on Codeforces](https://codeforces.com/problemset/status?my=on)