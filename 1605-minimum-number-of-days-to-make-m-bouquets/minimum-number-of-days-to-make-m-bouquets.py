class Solution:
    def possbile(self, arr,day,m,k):
        bouquet = cnt = 0
        for i in arr:
            if i <= day:
                cnt += 1
            else:
                bouquet += (cnt//k)
                cnt = 0
        bouquet += (cnt//k)
        return bouquet >= m


    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        low = min(bloomDay)
        high = max(bloomDay)
        sol = float('inf')
        if len(bloomDay) < (m*k):
            return -1
        while low <= high:
            mid = low + (high - low)//2

            if self.possbile(bloomDay,mid,m,k):
                sol = min(sol,mid)
                high = mid - 1
            else:
                low = mid + 1
        return sol if sol != float('inf') else -1
        