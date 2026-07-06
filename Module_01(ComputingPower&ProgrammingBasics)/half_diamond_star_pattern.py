"""
    Problem name: Half Diamond Star Pattern
    Platform: GeeksforGeeks
"""


n = int(input())

# code here
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()
for i in range(n-2,-1,-1):
    for j in range(i,-1,-1):
        print("*",end=" ")
    print()