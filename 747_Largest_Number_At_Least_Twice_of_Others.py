class Solution(object):
    def dominantIndex(self, nums):
        count=0
        index=0
        n=sorted(nums)
        for i in range(len(nums)):
            if nums[i]==max(nums):
                index=i
            if nums[i]*2<=max(nums):
                count+=1
        if count==len(nums)-1: 
            return index
        else:
            return -1
        
