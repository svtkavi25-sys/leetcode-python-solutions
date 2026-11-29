class Solution(object):
    def maxFreqSum(self, s):
        v=0
        c=0
        for i in set(s.lower()):
            if i in "aeiou":
                if v<s.count(i):
                    v=s.count(i)
            else:
                if c<s.count(i):
                    c=s.count(i)
        return v+c
