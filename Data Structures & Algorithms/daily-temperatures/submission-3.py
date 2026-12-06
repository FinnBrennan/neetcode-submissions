class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        output = [0] * len(temperatures)
        stack = []

        for day, temp in enumerate(temperatures):

            while stack and temp > stack[-1][1]:
                update = stack[-1]
                output[update[0]] = day - update[0]
                stack.pop()

            stack.append((day, temp))

        return output
