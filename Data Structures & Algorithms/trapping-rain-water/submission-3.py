class Solution:
    def trap(self, height: List[int]) -> int:
        
        total = 0
        l_pointer, r_pointer = 0, len(height) - 1

        left_max = height[l_pointer]
        right_max = height[r_pointer]

        while r_pointer > l_pointer:

            if height[l_pointer] < height[r_pointer]:
                # Then we have found a new heighest place for the right pointer to rest.
                left_max = max(height[l_pointer], left_max)

                # therefore we want to increase the left pointer until it is equal to or greater than the right pointer:
                total += left_max - height[l_pointer]
                l_pointer += 1

            else:
                right_max = max(height[r_pointer], right_max)
                total += right_max - height[r_pointer]
                r_pointer -= 1

        return total
        
                