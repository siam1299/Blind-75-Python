"""
Problem: 70. Climbing Stairs (Easy)
Link: https://leetcode.com/problems/climbing-stairs/
Time Complexity: O(n) | Space Complexity: O(n)
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1

        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]
