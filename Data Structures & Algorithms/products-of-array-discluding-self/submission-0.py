class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * (len(nums))

        prefix = 1
        for i in range(len(nums)):
            #set the i num to the i+1 index of res; index 1 gets defaulted to 1, last index gets cut off
            res[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            #run through the res array backwords, then multiply each index by nums array backwards from default value 1 to i-1
            res[i] *= postfix
            postfix *= nums[i]
        return res
        

