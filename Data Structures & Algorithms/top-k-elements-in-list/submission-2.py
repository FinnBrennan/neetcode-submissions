class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        


        # nums = [1,2,3,4,4,5,5,5] k = 2

        # {1:1, 2:1, 3:1, 4:2, 5:3}

        

        # Input: nums = [1,2,2,3,3,3], k = 2

        # Output: [2,3]

        #sort count descending on values


        count = {}
        for num in nums:
            count[num] = count.get(num, 0)+1

        return (sorted(count, key=count.get, reverse = True)[:k])





