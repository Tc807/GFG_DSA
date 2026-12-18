# Vowel or Not

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a character **ch** representing an English alphabet, determine whether it is a vowel or not.

 **Examples:** 

```
Input: ch = 'a'
Output: true
Explanation: 'a' is a vowel.
``` ```
Input: ch = 'Z'
Output: false
Explanation: 'Z' is not a vowel.
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-18T11:16:50.440Z  

```py
class Solution:
    def isVowel(self, ch: str) -> bool:
        # code here
        if ch.lower() in "aeiou":
            return True
        else :
            return False
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/vowel-or-not0831/1)