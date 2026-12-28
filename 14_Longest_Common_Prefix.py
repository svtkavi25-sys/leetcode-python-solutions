class Solution(object):
    def longestCommonPrefix(self, strs):
        n=strs[0]
        result=""
        for i in range(len(n)):
            p=n[:i+1]
            for j in range(len(strs)):
                if not strs[j].startswith(p):
                    return result
            result=p
        return result
