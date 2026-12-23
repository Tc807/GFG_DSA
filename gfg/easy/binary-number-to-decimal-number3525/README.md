# Binary to Decimal

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **b** representing a binary number, return its decimal equivalent as an integer.

 **Examples:** 

```
Input: b = "111"
Output: 7
Explanation: The decimal equivalent of the binary number 111 is 22 + 21 + 20 = 7.
``` ```
Input: b = "1010"
Output: 10
Explanation: The decimal equivalent of the binary number 1010 is 23 + 21 = 10.
``` ```
Input: b = "100001"
Output: 33
Explanation: The decimal equivalent of the binary number 100001 is 25 + 20 = 33.
```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T16:00:00.716Z  

```py
class Solution:
	def binaryToDecimal(self, b):
		# code here
		num=0
		p=0
		for i in range(len(b)-1,-1,-1):
		    num+=int(b[i])*(2**p)
		    p+=1
	    return num 
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/binary-number-to-decimal-number3525/1)