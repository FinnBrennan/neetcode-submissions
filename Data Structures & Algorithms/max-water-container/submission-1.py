class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        maximum = 0
        l_pointer, r_pointer = 0,len(heights)-1

        while r_pointer > l_pointer:

            length = r_pointer - l_pointer
            small = min(heights[r_pointer],heights[l_pointer])

            max_area = small*length
            maximum = max_area if max_area > maximum else maximum

            if heights[r_pointer] > heights[l_pointer]:
                l_pointer +=1

            elif heights[r_pointer] < heights[l_pointer]:
                r_pointer -=1

            else:
                r_pointer -=1

        return maximum

           


