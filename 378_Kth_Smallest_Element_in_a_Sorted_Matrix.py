class Solution(object):
    def kthSmallest(self, matrix, k):
        r=[]
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                r.append(matrix[i][j])
        r1=sorted(r)
        if len(r1)>=k:
            return r1[k-1]
