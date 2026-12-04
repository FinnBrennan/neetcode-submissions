class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        # input = nums = [1,2,2,3,3,3]

        # record {number: count}

        count = {}
        for num in nums:
            count[num] = count.get(num,0)+1

        return sorted(count, key=count.get, reverse = True)[:k]
        

        #output sorted list(record.values())[0,k]

