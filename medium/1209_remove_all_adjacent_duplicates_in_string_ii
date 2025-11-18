# 1209. Remove All Adjacent Duplicates in String II
# https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/

class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        # Initializing a list that will store another lists
        # with 2 elements each. The 1st element will be
        # the current character, and the 2nd element will
        # be a counter for how many times it has appeared 
        # consecutively.
        # Example: ["a", 3]

        stack = []

        for char in s:
            # Checking if the stack is not empty and then if
            # the current character matches the latest element
            # of the stack
            if stack and stack[-1][0] == char:
                if stack[-1][1] == k-1:
                    stack.pop()
                    # Removing a sequence of k-1 equal characters
                    # Before it became k-characters long
                else:
                    stack[-1][1] += 1
                    # Adding 1 to the counter of a character
            else:
                stack.append([char, 1])
                # Creating a list with the current character and
                # Initializing its counter

        # Assembling the final string using each element of the stack
        return "".join([char*count for char, count in stack])
