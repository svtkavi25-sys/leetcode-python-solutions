class Solution(object):
    def minimumAverage(self, nums): 
        r=[]
        n=sorted(nums)
        for i in range(len(n)/2): 
            r.append((n[0]+n[len(n)-1])/2.0)
            n.remove(n[0])
            n.remove(n[len(n)-1])
        return min(r)
