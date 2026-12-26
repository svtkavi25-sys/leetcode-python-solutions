class Solution(object):
    def toggleLightBulbs(self, bulbs):
        result=[]
        for i in range(len(bulbs)): 
            if bulbs.count(bulbs[i])%2!=0:
                result.append(bulbs[i])
        final=sorted(set(result))
        return final
