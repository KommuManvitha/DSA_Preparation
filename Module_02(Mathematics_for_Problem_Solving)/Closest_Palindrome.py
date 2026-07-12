"""
    Problem name: Closest Palindrome
    Platform: Geeks for Geeks
"""

class Solution:
    def closestPalindrome(self, num):
        num_rev=num[::-1]
        if num==num_rev:
            return num
        n=len(num)
        l=(n+1)//2
        pref=num[:l]
        arr=[]
        arr.append(int(pref)-1)
        arr.append(int(pref))
        arr.append(int(pref)+1)
        
        pal=[]
        if n%2!=0:
            for val in arr:
                v=str(val)[:-1]
                rev=v[::-1]
                val=str(val)+rev
                pal.append(val)
        else:
            for val in arr:
                v=str(val)
                rev=v[::-1]
                val=str(val)+rev
                pal.append(val)
        pal.append(str(int("9"*(n-1))))
        pal.append(str(int("1"+"0"*(n-1)+"1")))
        closest=int(pal[0])
        diff=abs(int(pal[0])-int(num))
        for i in range(1,len(pal)):
            if abs(int(pal[i])-int(num))<diff:
                closest=int(pal[i])
                diff=abs(int(pal[i])-int(num))
            elif abs(int(pal[i])-int(num))==diff:
                closest=min(int(pal[i]),closest)
                diff=abs(int(pal[i])-int(num))
            else:
                continue
        return closest     