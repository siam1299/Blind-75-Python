"""
Problem: 100. Same Tree (Easy)
Difficulty: Easy
Topic: Trees
Link: https://leetcode.com/problems/same-tree/
Time Complexity: O(n) | Space Complexity: O(h)
"""

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        if p is not None and q is None or p is None and q is not None:
            return False

        if p is not None and q is not None:
            if p.val != q.val:
                return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
