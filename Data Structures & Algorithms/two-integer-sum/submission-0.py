class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        
        seen = {}

        for i,x in enumerate(nums): 
            needs = target - x
            if needs in seen:
                return [seen[needs], i]
            seen[x] = i
        return[None]


        




