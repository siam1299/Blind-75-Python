"""
Problem: 20. Valid Parentheses (Easy)
Link: https://leetcode.com/problems/valid-parentheses/
Time Complexity: O(n) | Space Complexity: O(n)
"""


class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for bracket in s:
            if bracket == "(":
                stack.append(bracket)
            elif bracket == "{":
                stack.append(bracket)
            elif bracket == "[":
                stack.append(bracket)
            elif bracket == ")":
                if not stack:
                    return False
                top_bracket = stack[-1]
                if top_bracket == "(":
                    stack.pop()
                else:
                    return False
            elif bracket == "}":
                if not stack:
                    return False
                top_bracket = stack[-1]
                if top_bracket == "{":
                    stack.pop()
                else:
                    return False
            elif bracket == "]":
                if not stack:
                    return False
                top_bracket = stack[-1]
                if top_bracket == "[":
                    stack.pop()
                else:
                    return False

        return not stack
