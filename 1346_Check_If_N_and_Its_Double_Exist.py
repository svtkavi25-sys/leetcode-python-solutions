class Solution(object):
    def checkIfExist(self, arr):
        for i in range(len(arr)):
            if arr[i]*2 in arr[:i]+arr[i+1:]:
                return True

        return False
        
