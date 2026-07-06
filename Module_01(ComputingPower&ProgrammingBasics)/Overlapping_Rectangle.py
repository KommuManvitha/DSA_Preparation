"""
    Problem name: Rectangle Overlap
    Platform: Leetcode
"""
from typing import List

class Solution:
    def isRectangleOverlap(self, rec1: List[int], rec2: List[int]) -> bool:
        a1,b1,a2,b2=rec1
        c1,d1,c2,d2=rec2
        if (c1>=a2 or d1>=b2) or (a1>=c2 or b1>=d2):
            return False
        return True


# Main Program
if __name__ == "__main__":
    rec1 = list(map(int,input().split()))
    rec2 = list(map(int,input().split()))

    obj = Solution()
    result = obj.isRectangleOverlap(rec1, rec2)

    print(result)