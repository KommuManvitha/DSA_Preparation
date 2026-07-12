"""
    Problem name: GCD of an Array
    Platform: Geeks for Geeks
"""

class Solution:
    def gcd(self, n, arr):
        # code here 
        min_ele=min(arr)
        
        for i in range(min_ele,0,-1):
            flag=True
            for num in arr:
                if num%i!=0:
                    flag=False
                    break
            if flag:
                return i
        else:
            return 1
                