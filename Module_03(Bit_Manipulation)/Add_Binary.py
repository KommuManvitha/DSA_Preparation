"""
    Problem name: Add Binary
    Platform: Leet Code
"""

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        A=int(a,2)
        B=int(b,2)
        return bin(A+B)[2:]