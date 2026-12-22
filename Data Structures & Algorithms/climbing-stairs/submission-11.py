class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 3:
            return n

        prev1, prev2 = 1, 1
        for i in range(n - 1):
            temp = prev1 + prev2
            prev1 = prev2
            prev2 = temp
        return prev2