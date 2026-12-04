class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        

        seen = set(nums)
        best = 1

        for start_node in seen:
            if start_node -1 not in seen:
                length = 1
                while start_node +1 in seen:
                    length+=1
                    start_node +=1
                if length>best:
                    best = length

              
        return best
            
            

            
