"""
    Problem name: Pow(x,n)
    Platform: Leetcode
"""


class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n<0:
            x=1/x
            n=-n
        ans=1
        while n>0:
            if n%2==1:
                ans*=x
            x*=x
            n//=2
        return ans

if __name__=="__main__":
    x,n=input().split()
    x=float(x)
    n=int(n)
    obj=Solution()
    res=obj.myPow(x,n)
    print(res)