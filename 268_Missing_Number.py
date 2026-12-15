class Solution(object):
    def missingNumber(self, nums):
        if len(nums)>0: 
            if len(nums)>0:
                result=""
                search=[]
                for i in range(max(nums)+1):
                    search.append(i)
                for i in range(len(search)):
                    if search[i] not in nums:
                        result=str(search[i])
                        break
                if result=="":
                    return max(nums)+1
                else:
                    return int(result)
            else:
                return 0
