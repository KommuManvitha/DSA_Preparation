"""
    Problem name: Palindrome Binary
    Platform: Geeks for Geeks
"""

class Solution:
    def isBinaryPalindrome(self, n):
        # code here
        num_bin=bin(n)[2:]
        return num_bin==num_bin[::-1]
        