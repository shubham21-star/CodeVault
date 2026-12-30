# 3Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Wissen Technology
Visa
oyo
Wix
Adobe

Given an integer array nums, return all the triplets `[nums[i], nums[j], nums[k]]` such that `i != j`, `i != k`, and `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.

Notice that the solution set must not contain duplicate triplets.

 

Original
Java
 **Example 1:** 

```
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation: 
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.

```

 **Example 2:** 

```
Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.

```

 **Example 3:** 

```
Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.

```

 

 **Constraints:** 

- `3 <= nums.length <= 3000`
- `-105 <= nums[i] <= 105`

## Solution

**Language:** Java  
**Runtime:** 1839 ms (beats 5.00%)  
**Memory:** 63.3 MB (beats 6.83%)  
**Submitted:** 2026-12-30T16:15:24.556Z  

```java
class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        HashSet<String> seen = new HashSet<>();

        for(int i = 0; i < nums.length; i++) {
            HashSet<Integer> set = new HashSet<>();

            for(int j = i + 1; j < nums.length; j++) {
                int needed = -(nums[i] + nums[j]);

                if(set.contains(needed)) {
                    int a = nums[i];
                    int b = nums[j];
                    int c = needed;

                    int[] arr = {a, b, c};
                    Arrays.sort(arr);

                    String key = arr[0] + "," + arr[1] + "," + arr[2];

                    if(!seen.contains(key)) {
                        result.add(Arrays.asList(arr[0], arr[1], arr[2]));
                        seen.add(key);
                    }
                }

                set.add(nums[j]);
            }
        }

        return result;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/3sum/)