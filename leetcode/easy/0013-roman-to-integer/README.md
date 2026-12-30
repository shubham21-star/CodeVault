# Roman to Integer

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

AMD
Yahoo
IBM
Warnermedia
Virtusa

Roman numerals are represented by seven different symbols: `I`, `V`, `X`, `L`, `C`, `D` and `M`.

```
Symbol Value
I 1
V 5
X 10
L 50
C 100
D 500
M 1000
```

For example, `2` is written as `II` in Roman numeral, just two ones added together. `12` is written as `XII`, which is simply `X + II`. The number `27` is written as `XXVII`, which is `XX + V + II`.

Roman numerals are usually written largest to smallest from left to right. However, the numeral for four is not `IIII`. Instead, the number four is written as `IV`. Because the one is before the five we subtract it making four. The same principle applies to the number nine, which is written as `IX`. There are six instances where subtraction is used:

- `I` can be placed before `V` (5) and `X` (10) to make 4 and 9. 
- `X` can be placed before `L` (50) and `C` (100) to make 40 and 90. 
- `C` can be placed before `D` (500) and `M` (1000) to make 400 and 900.

Given a roman numeral, convert it to an integer.

 

Original
Java
 **Example 1:** 

```
Input: s = "III"
Output: 3
Explanation: III = 3.

```

 **Example 2:** 

```
Input: s = "LVIII"
Output: 58
Explanation: L = 50, V= 5, III = 3.

```

 **Example 3:** 

```
Input: s = "MCMXCIV"
Output: 1994
Explanation: M = 1000, CM = 900, XC = 90 and IV = 4.

```

 

 **Constraints:** 

- `1 <= s.length <= 15`
- `s` contains only the characters `('I', 'V', 'X', 'L', 'C', 'D', 'M')`.
- It is **guaranteed**  that `s` is a valid roman numeral in the range `[1, 3999]`.

## Solution

**Language:** Java  
**Runtime:** 6 ms (beats 84.12%)  
**Memory:** 46.3 MB (beats 15.38%)  
**Submitted:** 2026-12-30T16:14:55.447Z  

```java
class Solution {
    public int romanToInt(String s) {

        int total = 0;

        for(int i = 0; i < s.length(); i++) {

            int value = 0;

            if(s.charAt(i) == 'I') value = 1;
            else if(s.charAt(i) == 'V') value = 5;
            else if(s.charAt(i) == 'X') value = 10;
            else if(s.charAt(i) == 'L') value = 50;
            else if(s.charAt(i) == 'C') value = 100;
            else if(s.charAt(i) == 'D') value = 500;
            else if(s.charAt(i) == 'M') value = 1000;

            if(i + 1 < s.length() && value < getValue(s.charAt(i + 1))) {
                total -= value;
            }
            else {
                total += value;
            }
        }

        return total;
    }

    public int getValue(char ch) {

        if(ch == 'I') return 1;
        if(ch == 'V') return 5;
        if(ch == 'X') return 10;
        if(ch == 'L') return 50;
        if(ch == 'C') return 100;
        if(ch == 'D') return 500;
        return 1000;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/roman-to-integer/)