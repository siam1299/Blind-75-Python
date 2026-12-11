"""
Problem: 1. Two Sum (Easy)
Link: https://leetcode.com/problems/two-sum/
Time Complexity: O(n) | Space Complexity: O(n)
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, number in enumerate(nums):
            needed = target - number
            if needed in seen:
                return [seen[needed], index]
            seen[number] = index
