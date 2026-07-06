"""
    Problem name: Count Primes
    Platform: Leetcode
"""


def countPrimes(n: int) -> int:
    if n<=1:
        return 0
    cnt=0
    for num in range(2,n):
        prime=True
        i=2
        while i*i<=num:
            if num%i==0:
                prime=False
                break
            i+=1
        if prime:
            cnt+=1
    return cnt

if __name__=="__main__":
    n=int(input())
    res=countPrimes(n)
    print(res)