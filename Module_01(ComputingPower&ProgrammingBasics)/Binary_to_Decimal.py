"""
    Problem name: Binary to Decimal
    Platform: GeeksforGeeks
"""

class Solution:
	def binaryToDecimal(self, b):
		# code here
		ans=0
		n=len(b)
		for i in range(n):
			ans+=int(b[i])*(2**(n-i-1))
		return ans


if __name__ == "__main__":
    b = input()

    obj = Solution()
    print(obj.binaryToDecimal(b))