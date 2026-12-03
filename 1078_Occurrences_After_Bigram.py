class Solution(object):
    def findOcurrences(self, text, first, second):
        t=text.split()
        result=[]
        for i in range(len(t)-2):
            if t[i]==first and t[i+1]==second:
                result.append(t[i+2])
        return result
