# 394. Decode String
# https://leetcode.com/problems/decode-string/description/

class Solution:
    def decodeString(self, s: str) -> str:
        final_string = "" # Stores the final string
        opened_brackets = [] # Tracks strings being built
        repeat_quantity = "" # Tracks the repeat amount of a string

        for char in s:
            if char.isnumeric():
                # Reading repeat amount from left to right
                repeat_quantity = str(repeat_quantity) + str(char)
            elif char == "[":
                # Initializing an empty string and storing its repeat amount
                opened_brackets.append(["", int(repeat_quantity)])
                # Resetting the repeat amount
                repeat_quantity = ""
            elif char == "]":
                # Checking if the current string being closed is enclosed by another one
                if len(opened_brackets) > 1:
                    opened_brackets[-2][0] += opened_brackets[-1][0] * opened_brackets[-1][1]
                else:
                    # If it isn't then it just gets appeneded to the final string
                    final_string += opened_brackets[-1][0] * opened_brackets[-1][1]
                
                # In either case, a closing bracket triggers the removal of the latest element
                opened_brackets.pop()
            else:
                # If the element is enclosed by brackets it can't be appended to the final string directly
                if opened_brackets:
                    opened_brackets[-1][0] += char
                # If that's notn the case, we append it to the string directly
                else:
                    final_string += char
            
        return final_string
