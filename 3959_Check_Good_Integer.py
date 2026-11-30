class Solution(object):
    def checkGoodInteger(self, n):
        digitsum=0
        squaresum=0
        for i in str(n):
            digitsum+=int(i)
            squaresum+=int(i)*int(i)
        return (squaresum-digitsum)>=50 
