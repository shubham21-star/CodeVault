# Group Anagrams

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Avito
Disney
Adobe
Yelp
Workday

Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

 

Original
Java
 **Example 1:** 

 **Input:** strs = ["eat","tea","tan","ate","nat","bat"]

 **Output:** [["bat"],["nat","tan"],["ate","eat","tea"]]

 **Explanation:** 

- There is no string in strs that can be rearranged to form `"bat"`.
- The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.
- The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.

 **Example 2:** 

 **Input:** strs = [""]

 **Output:** [[""]]

 **Example 3:** 

 **Input:** strs = ["a"]

 **Output:** [["a"]]

 

 **Constraints:** 

- `1 <= strs.length <= 104`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Solution

**Language:** Java  
**Runtime:** 1 ms  
**Memory:** 42.8 MB  
**Submitted:** 2026-12-30T16:21:01.132Z  

```java
import java.util.*;

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {

        List<List<String>> answer = new ArrayList<>();
        boolean[] used = new boolean[strs.length];

        for(int i = 0; i < strs.length; i++) {

            if(used[i]) {
                continue;
            }

            List<String> group = new ArrayList<>();
            group.add(strs[i]);
            used[i] = true;

            char[] first = strs[i].toCharArray();
            Arrays.sort(first);

            for(int j = i + 1; j < strs.length; j++) {

                if(used[j]) {
                    continue;
                }

                char[] second = strs[j].toCharArray();
                Arrays.sort(second);

                if(Arrays.equals(first, second)) {
                    group.add(strs[j]);
                    used[j] = true;
                }
            }

            answer.add(group);
        }

        return answer;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/group-anagrams/)