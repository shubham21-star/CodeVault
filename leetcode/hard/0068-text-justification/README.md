# Text Justification

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Airbnb
Karat
SIG
Visa
Capital One

Given an array of strings `words` and a width `maxWidth`, format the text such that each line has exactly `maxWidth` characters and is fully (left and right) justified.

You should pack your words in a greedy approach; that is, pack as many words as you can in each line. Pad extra spaces `' '` when necessary so that each line has exactly `maxWidth` characters.

Extra spaces between words should be distributed as evenly as possible. If the number of spaces on a line does not divide evenly between words, the empty slots on the left will be assigned more spaces than the slots on the right.

For the last line of text, it should be left-justified, and no extra space is inserted between words.

 **Note:** 

- A word is defined as a character sequence consisting of non-space characters only.
- Each word's length is guaranteed to be greater than `0` and not exceed `maxWidth`.
- The input array `words` contains at least one word.

 

Original
Java
 **Example 1:** 

```
Input: words = ["This", "is", "an", "example", "of", "text", "justification."], maxWidth = 16
Output:
[
   "This    is    an",
   "example  of text",
   "justification.  "
]
```

 **Example 2:** 

```
Input: words = ["What","must","be","acknowledgment","shall","be"], maxWidth = 16
Output:
[
  "What   must   be",
  "acknowledgment  ",
  "shall be        "
]
Explanation: Note that the last line is "shall be " instead of "shall be", because the last line must be left-justified instead of fully-justified.
Note that the second line is also left-justified because it contains only one word.
```

 **Example 3:** 

```
Input: words = ["Science","is","what","we","understand","well","enough","to","explain","to","a","computer.","Art","is","everything","else","we","do"], maxWidth = 20
Output:
[
  "Science  is  what we",
  "understand      well",
  "enough to explain to",
  "a  computer.  Art is",
  "everything  else  we",
  "do                  "
]
```

 

 **Constraints:** 

- `1 <= words.length <= 300`
- `1 <= words[i].length <= 20`
- `words[i]` consists of only English letters and symbols.
- `1 <= maxWidth <= 100`
- `words[i].length <= maxWidth`

## Solution

**Language:** Java  
**Runtime:** 2 ms (beats 15.08%)  
**Memory:** 43 MB (beats 14.83%)  
**Submitted:** 2027-01-02T16:45:47.374Z  

```java
class Solution {
    public List<String> fullJustify(String[] words, int maxWidth) {

        List<String> result = new ArrayList<>();
        int i = 0;

        while(i < words.length) {

            int j = i;
            int length = 0;

            while(j < words.length && length + words[j].length() + (j - i) <= maxWidth) {
                length += words[j].length();
                j++;
            }

            int spaces = maxWidth - length;
            int gap = j - i - 1;

            String line = "";

            if(j == words.length || gap == 0) {

                for(int k = i; k < j; k++) {
                    line += words[k];

                    if(k < j - 1) {
                        line += " ";
                    }
                }

                while(line.length() < maxWidth) {
                    line += " ";
                }

            } else {

                int eachSpace = spaces / gap;
                int extraSpace = spaces % gap;

                for(int k = i; k < j; k++) {

                    line += words[k];

                    if(k < j - 1) {

                        for(int x = 0; x < eachSpace; x++) {
                            line += " ";
                        }

                        if(extraSpace > 0) {
                            line += " ";
                            extraSpace--;
                        }
                    }
                }
            }

            result.add(line);
            i = j;
        }

        return result;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/text-justification/)