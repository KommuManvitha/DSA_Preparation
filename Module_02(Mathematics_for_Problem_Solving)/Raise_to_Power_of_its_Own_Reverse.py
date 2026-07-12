"""
    Problem name: Raise to Power of its Own Reverse
    Platform: Geeks for Geeks
"""

class Solution:
    def reverseexponentiation(self, n):
        # code here
        num=int(str(n)[::-1])
        res=1
        for i in range(num):
            res*=n
        return res
        
        