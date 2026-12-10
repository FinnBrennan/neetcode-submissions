class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:


        stack = []
        biggest_so_far = 0
        n = len(heights)

        for index, height in enumerate(heights):


            while stack and heights[stack[-1]] >= height:
                top_index = stack.pop()
                left = stack[-1] if stack else -1
                width = index - left - 1
                biggest_so_far = max(biggest_so_far, heights[top_index] * width)
            stack.append(index)

        while stack:
            top_index = stack.pop()
            left = stack[-1] if stack else -1
            width = n - left - 1
            biggest_so_far = max(biggest_so_far, heights[top_index] * width)

        return biggest_so_far


        
        
