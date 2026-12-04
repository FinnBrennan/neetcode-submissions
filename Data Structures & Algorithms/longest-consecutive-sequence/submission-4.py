class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        

        seen = set(nums)
        best = 1

        for curr in seen:

            if curr -1 not in seen:
                length = 1

                while curr +1 in seen:
                    length+=1
                    curr +=1
                if length>best:
                    best = length

              
        return best
            
            

            
