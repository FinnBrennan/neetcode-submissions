class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        

        output = [1]*len(nums)

        #Pre 
        for index in range(0,len(nums)):
            if index == 0:
                prefix = 1
            else:
                prefix *= nums[index-1] 

            output[index] = prefix 

        #Post
        for index in range(len(nums)-1, -1, -1):
            
            if index == (len(nums)-1):
                postfix = 1
            else: 
                postfix *= nums[index+1]
            output[index] *= postfix


        return output
