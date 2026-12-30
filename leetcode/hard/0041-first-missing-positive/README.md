# First Missing Positive

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Netskope
MakeMyTrip
ServiceNow
Zomato
Myntra

Given an unsorted integer array `nums`. Return the *smallest positive integer* that is *not present* in `nums`.

You must implement an algorithm that runs in `O(n)` time and uses `O(1)` auxiliary space.

 

Original
Java
 **Example 1:** 

```
Input: nums = [1,2,0]
Output: 3
Explanation: The numbers in the range [1,2] are all in the array.

```

 **Example 2:** 

```
Input: nums = [3,4,-1,1]
Output: 2
Explanation: 1 is in the array but 2 is missing.

```

 **Example 3:** 

```
Input: nums = [7,8,9,11,12]
Output: 1
Explanation: The smallest positive integer 1 is missing.

```

 

 **Constraints:** 

- `1 <= nums.length <= 105`
- `-231 <= nums[i] <= 231 - 1`

## Solution

**Language:** Java  
**Runtime:** 18 ms (beats 24.69%)  
**Memory:** 88.5 MB (beats 16.81%)  
**Submitted:** 2026-12-30T16:19:58.027Z  

```java
class Solution {
    public int firstMissingPositive(int[] nums) {

        Arrays.sort(nums);

        int value =1;

        for(int i=0; i<nums.length; i++){

            if(nums[i] == value){
                value++;
            }
        }
        
        return value;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/first-missing-positive/)