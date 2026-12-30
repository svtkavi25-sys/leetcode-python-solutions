class Solution(object):
    def kthDistinct(self, arr, k):
        result=[]
        for i in range(len(arr)):
            if arr.count(arr[i])==1:
                result.append(arr[i]) 
        if len(result)!=0 and len(result)>=k:
            return result[k-1]
        else:
            return ""
