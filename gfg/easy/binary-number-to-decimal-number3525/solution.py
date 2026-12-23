class Solution:
	def binaryToDecimal(self, b):
		# code here
		num=0
		p=0
		for i in range(len(b)-1,-1,-1):
		    num+=int(b[i])*(2**p)
		    p+=1
	    return num 