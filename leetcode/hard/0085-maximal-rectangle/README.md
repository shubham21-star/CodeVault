# Maximal Rectangle

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Zeta
Sprinklr
Google
Zoho
Amazon

Given a `rows x cols` binary `matrix` filled with `0`'s and `1`'s, find the largest rectangle containing only `1`'s and return *its area*.

 

Original
Java
 **Example 1:** 

```
Input: matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
Output: 6
Explanation: The maximal rectangle is shown in the above picture.

```

 **Example 2:** 

```
Input: matrix = [["0"]]
Output: 0

```

 **Example 3:** 

```
Input: matrix = [["1"]]
Output: 1

```

 

 **Constraints:** 

- `rows == matrix.length`
- `cols == matrix[i].length`
- `1 <= rows, cols <= 200`
- `matrix[i][j]` is `'0'` or `'1'`.

## Solution

**Language:** Java  
**Runtime:** 23 ms (beats 32.04%)  
**Memory:** 50.8 MB (beats 25.78%)  
**Submitted:** 2027-01-02T16:47:10.106Z  

```java
class Solution {
    public int maximalRectangle(char[][] matrix) {
        if (matrix.length == 0) return 0;

        int m = matrix.length, n = matrix[0].length;
        int[] heights = new int[n];
        int maxArea = 0;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                heights[j] = matrix[i][j] == '1'
                    ? heights[j] + 1 : 0;
            }

            Stack<Integer> st = new Stack<>();

            for (int j = 0; j <= n; j++) {
                int h = j == n ? 0 : heights[j];

                while (!st.isEmpty() &&
                       heights[st.peek()] > h) {
                    int height = heights[st.pop()];
                    int width = st.isEmpty()
                        ? j : j - st.peek() - 1;

                    maxArea = Math.max(maxArea, height * width);
                }

                st.push(j);
            }
        }

        return maxArea;
    }
}

```

---

[View on LeetCode](https://leetcode.com/problems/maximal-rectangle/)