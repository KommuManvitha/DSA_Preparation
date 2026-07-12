"""
    Problem name: Reverse Bits
    Platform: Leet Code
"""

class Solution:
    def reverseBits(self, n: int) -> int:
        num=bin(n)[2:].zfill(32)
        rev_num=num[::-1]
        return int(rev_num,2)