class Solution(object):
    def isSubsequence(self, s, t):
        r=""
        for i in t:
            if len(r) < len(s) and i == s[len(r)]:                
                r+=i
        return s==r 
