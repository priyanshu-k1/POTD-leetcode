class Solution:
    def mySqrt(self, x: int) -> int:
        low = 1
        high = x
        sol = x
        while low <= high:
            mid = low + (high - low)//2
            if (mid*mid) <= x:
                sol = mid
                low = mid + 1
            elif (mid*mid) > x:
                high = mid - 1
            else:
                low = mid + 1
        return sol