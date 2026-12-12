class Solution(object):
    def countNumbersWithUniqueDigits(self, n):
        ans = 1
        cur = 9
        for length in range(1, min(n, 10) + 1):
            ans += cur
            cur *= (10 - length)
        return ans
