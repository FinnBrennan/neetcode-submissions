class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        



        output = []

        # 1 Indexed, so output +=1

        l_pointer, r_pointer = 0, len(numbers) - 1

        while r_pointer > l_pointer:

            adds = numbers[l_pointer] + numbers[r_pointer]
            if adds == target:
                return [l_pointer + 1, r_pointer + 1]

            elif adds > target:
                r_pointer -= 1
            else:
                l_pointer += 1

        return output