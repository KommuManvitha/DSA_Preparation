"""
    Problem name: Right-Angled Number Triangle Pattern
    Platform: GeeksforGeeks
"""

n = int(input())

for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()