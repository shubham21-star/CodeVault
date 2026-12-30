# Trapping Rain Water

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Cadence
Goldman Sachs
Zenefits
X
Walmart Labs

Given `n` non-negative integers representing an elevation map where the width of each bar is `1`, compute how much water it can trap after raining.

 

Original
Java
 **Example 1:** 

```
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.

```

 **Example 2:** 

```
Input: height = [4,2,0,3,2,5]
Output: 9

```

 

 **Constraints:** 

- `n == height.length`
- `1 <= n <= 2 * 104`
- `0 <= height[i] <= 105`

## Solution

**Language:** Java  
**Runtime:** 1 ms (beats 99.81%)  
**Memory:** 48.6 MB (beats 8.09%)  
**Submitted:** 2026-12-30T16:20:11.522Z  

```java
class Solution {
    public int trap(int[] height) {
        int n = height.length;

        if(n == 0) {
            return 0;
        }

        int[] left = new int[n];
        int[] right = new int[n];

        left[0] = height[0];

        for(int i = 1; i < n; i++) {
            left[i] = Math.max(left[i - 1], height[i]);
        }

        right[n - 1] = height[n - 1];

        for(int i = n - 2; i >= 0; i--) {
            right[i] = Math.max(right[i + 1], height[i]);
        }

        int water = 0;

        for(int i = 0; i < n; i++) {
            int minimum = Math.min(left[i], right[i]);
            water += minimum - height[i];
        }

        return water;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/trapping-rain-water/)