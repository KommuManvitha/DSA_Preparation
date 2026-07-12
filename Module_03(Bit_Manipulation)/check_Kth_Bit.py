"""
    Problem name: Check Kth Bit
    Platform: Geeks for Geeks
"""


class Solution:
    def checkKthBit(self, n, k):
        # code here
        return n&(1<<k)