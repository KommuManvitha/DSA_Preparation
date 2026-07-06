"""
    Problem name: Find Greatest Common Divisor of Array
    Platform: Leetcode
"""
from typing import List

class Solution:
    def findGCD(self, nums: List[int]) -> int:
        a=max(nums)
        b=min(nums)
        while b:
            a,b=b,a%b
        return a
    

if __name__=="__main__":
    arr=list(map(int,input().split()))
    obj=Solution()
    ans=obj.findGCD(arr)
    print(ans)