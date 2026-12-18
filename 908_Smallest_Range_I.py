class Solution(object):
    def smallestRangeI(self, nums, k):
        return max(0, (max(nums) - k) - (min(nums) + k))
