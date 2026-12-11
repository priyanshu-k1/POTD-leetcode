class Solution:
    def eat(self,arr,val):
        ate = 0
        for i in arr:
            ate += (i + val - 1)//val
        return ate

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        sol = float('inf')

        while low <= high:
            mid = low + (high - low)//2

            if self.eat(piles,mid) <= h:
                sol = min(sol,mid)
                high = mid -1
            else:
                low = mid + 1
        return sol