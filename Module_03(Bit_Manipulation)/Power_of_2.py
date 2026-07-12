"""
    Problem name: Power of 2
    Platform: Geeks for Geeks
"""

class Solution:
    def isPowerofTwo(self, n):
        # code here
        if n<1:
            return False
        return False if n&(n-1) else True