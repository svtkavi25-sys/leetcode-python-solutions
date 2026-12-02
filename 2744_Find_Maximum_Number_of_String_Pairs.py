class Solution(object):
    def maximumNumberOfStringPairs(self, words):
        count=0
        w=list(set(words))
        for i in range(len(w)):
            for j in range(i+1,len(w)):
                if w[i]==w[j][::-1]:
                    count+=1
        return count
        
