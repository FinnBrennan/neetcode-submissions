class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        brackets = {'(':')', '{': '}', '[':']'}
        closed = set(brackets.values())

        for bracket in s:
            if not stack and bracket in closed:
                return False

            elif bracket in brackets:
                stack.append(bracket)
            else:
                if stack and bracket != brackets[stack[-1]]:
                    return False
                elif stack:
                    stack.pop()
        if not stack:
            return True
        return False
        




    #Is this open of closed

    # if open -> push to stackj





# ([{]}])