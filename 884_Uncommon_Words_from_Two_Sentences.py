class Solution(object):
    def uncommonFromSentences(self, s1, s2):
        a=s1.split(" ")+s2.split(" ")
        print(a)
        result=[]    
        for i in range(len(a)):
            if a.count(a[i])==1:
                result.append(a[i])
        return result
