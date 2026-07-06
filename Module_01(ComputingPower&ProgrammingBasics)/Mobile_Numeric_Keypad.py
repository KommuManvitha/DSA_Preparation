"""
    Problem name: Mobile numeric keypad
    Platform: GeeksforGeeks
"""


class Solution:
    def getCount(self, n):
        # code here
        moves = {
            0: [0, 8],
            1: [1, 2, 4],
            2: [2, 1, 3, 5],
            3: [3, 2, 6],
            4: [4, 1, 5, 7],
            5: [5, 2, 4, 6, 8],
            6: [6, 3, 5, 9],
            7: [7, 4, 8],
            8: [8, 5, 7, 9, 0],
            9: [9, 6, 8]
        }
        prev = [1] * 10

        for _ in range(2, n + 1):
            cur = [0] * 10

            for digit in range(10):
                for nxt in moves[digit]:
                    cur[digit] += prev[nxt]

            prev = cur

        return sum(prev)


# Main Program
if __name__ == "__main__":
    n = int(input())

    obj = Solution()
    result = obj.getCount(n)

    print(result)