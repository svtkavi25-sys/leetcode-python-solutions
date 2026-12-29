class Solution(object):
    def reverseVowels(self, s): 
        v,r,result=[],[],[] 
        vowels=["a","e","i","o","u"]
        for i in s:
            if i.lower() in vowels:
                v.append(i)
        v1=v[::-1]
        j=0
        for i in range(len(s)):
            if s[i].lower() in vowels:
                result.append(v1[j])
                j+=1 
            else:
                result.append(s[i])
        return "".join(result)
