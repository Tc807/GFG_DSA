# Sum of Natural Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer **n**, compute the sum of all natural numbers from 1 to n (inclusive).

 **Examples:** 

```
Input: n = 6
Output: 21
Explanation: The sum of natural numbers up to 6 is: 1 + 2 + 3 + 4 + 5 + 6 = 21.
``` ```
Input: n = 4
Output: 10
Explanation: The sum of natural numbers up to 4 is: 1 + 2 + 3 + 4 = 10.
```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T16:15:23.721Z  

```py
n = int(input())

# code here
a=0
for i in range(1,n+1):
    a+=i
print(a)    
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/reverse-coding2452/1)