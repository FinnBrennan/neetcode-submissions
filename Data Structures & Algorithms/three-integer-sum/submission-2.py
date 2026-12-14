class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        output = []
        for number_index in range(len(nums) - 1):

            if number_index != 0 and nums[number_index - 1] == nums[number_index]:
                continue
            l_pointer, r_pointer = number_index + 1, len(nums) - 1
            target = 0 - nums[number_index]

            # # two pointer the rest of it.
            while l_pointer < r_pointer:

                adds = nums[l_pointer] + nums[r_pointer]
                if adds == target:
                    output.append([nums[number_index], nums[l_pointer], nums[r_pointer]])
                    r_pointer -= 1
                    l_pointer += 1

                    while nums[l_pointer] == nums[l_pointer - 1] and r_pointer > l_pointer:
                        l_pointer += 1

                elif adds > target:
                    r_pointer -= 1
                elif adds < target:
                    l_pointer += 1

        return output
