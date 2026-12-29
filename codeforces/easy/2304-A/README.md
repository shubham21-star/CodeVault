# Tired Knights

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green) ![Rating](https://img.shields.io/badge/Rating-*800-blue) ![Contest](https://img.shields.io/badge/Contest-Codeforces%20Round%201142%20(Div.%203)-orange)

## Problem

A. Tired Knights
 **time limit per test:** 1 second
 **memory limit per test:** 256 megabytes

There are $n$ knights in a row. Their strengths, from left to right, are $a_1,a_2,\ldots,a_n$.

While at least two knights remain, choose any two adjacent knights to duel. The stronger knight wins. If the knights are equally strong, either one can win. The loser leaves the row. The winner gets tired from the duel, so their strength decreases by $1$.

In other words, if the two knights have strengths $x$ and $y$ before the duel, a single knight of strength $\max(x,y)-1$ remains in their place after the duel. All other knights stay in the same order. A knight's strength can become zero or negative during the process.

What is the maximum possible strength of the last remaining knight?

Input

Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$). The description of the test cases follows.

The first line of each test case contains an integer $n$ ($2\le n\le 50$) — the number of knights.

The second line contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1\le a_i\le10^9$) — their initial strengths.

Output

For each test case, print the maximum possible strength of the last remaining knight.

Example
input
```
6
3
10 1 1
3
9 10 9
4
1 5 1 5
5
1 1 2 1 1
2
1 1
6
1 1 5 5 1 1
```
output
```
9
8
4
0
0
3
```
Note

In the first test case, the two knights of strength $1$ can duel first. This leaves strengths $10$ and $0$, and the final duel leaves strength $9$.

In the second test case, the two knights of strength $9$ cannot duel each other first because they are not adjacent. Either possible first duel leaves two knights of strength $9$, so the final strength is $8$.

In the third test case, we can choose the two leftmost knights for each duel. The row of strengths changes from $[1,5,1,5]$ to $[4,1,5]$, then to $[3,5]$, and finally to $[4]$.

In the fourth test case, the first two knights can duel, followed by the last two. This leaves three knights with strengths $[0,2,0]$. Either choice of the next pair leads to a final strength of $0$.

## Solution

**Language:** Python  
**Runtime:** 31 ms  
**Memory:** 100 KB  
**Submitted:** 2026-12-29T17:56:11.059Z  

```py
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
```

---

[View on Codeforces](https://codeforces.com/problemset/status?my=on)