class Solution(object):
    def findSpecialInteger(self, arr):
        c=0
        result=0
        for i in range(len(arr)):
            if c<=arr.count(arr[i]):
                c=arr.count(arr[i])
                result=arr[i]
        return result
