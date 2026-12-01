from math import lcm
class Solution:
    def cntUgly(self,n,a,b,c,ab,bc,ca,abc):
        cnt = n//a + n//b + n//c
        cnt -= n//ab
        cnt -= n//bc
        cnt -= n//ca
        cnt += n//abc
        return cnt
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a,b)
        bc = lcm(b,c)
        ca = lcm(c,a)
        abc = lcm(ab,c)
        res = 0
        low = 1
        high = 2 * 10**9

        while low <= high:
            mid = low + (high - low)//2
            if self.cntUgly(mid,a,b,c,ab,bc,ca,abc) >= n:
                res = mid
                high = mid -1
            else:
                low = mid + 1
        return res
        