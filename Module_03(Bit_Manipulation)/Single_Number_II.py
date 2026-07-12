"""
    Problem name: Single Number II
    Platform: Leet Code
"""

from typing import List
class Solution:
    def singleNumber(self, nums: List[int]) -> int:

        def checkbit(val,i):
            return (val & (1<<i) != 0)

        ans=0
        n=len(nums)
        for i in range(32):
            cnt=0
            for j in range(n):
                if checkbit(nums[j],i):
                    cnt+=1
            if cnt%3==1:
                ans|=(1<<i)
        if ans >= (1 << 31):
            ans -= (1 << 32)
        return ans