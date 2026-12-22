class Solution(object):
    def secondHighest(self, s):
        n=[]
        for i in s:
            if i.isdigit():
                n.append(int(i))
        f=sorted(list(set(n)))
        if len(f)>1:
            return f[-2]
        else:
            return -1
