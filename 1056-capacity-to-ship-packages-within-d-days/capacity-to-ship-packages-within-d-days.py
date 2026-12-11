class Solution:
    def dayToShip(self,arr,cap):
        load = 0
        days = 1
        for i in arr:
            if (i + load) > cap:
                load = i
                days += 1
            else:
                load += i
        return days
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        sol = float('inf')

        while low <= high:
            mid = low + (high - low)//2

            if self.dayToShip(weights,mid) <= days:
                sol = min(sol,mid)
                high = mid - 1
            else:
                low = mid + 1
        return sol