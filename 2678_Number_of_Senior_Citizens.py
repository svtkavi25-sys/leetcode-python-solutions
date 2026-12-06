class Solution(object):
    def countSeniors(self, details):
        count=0
        for i in range(len(details)):
            if int(details[i][11:13])>60: 
                count+=1
        return count
