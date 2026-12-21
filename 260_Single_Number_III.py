class Solution(object):
    def singleNumber(self, nums):
        result=[]
        for i in range(len(nums)):
            if nums.count(nums[i])==1:
                result.append(nums[i])
        return result
