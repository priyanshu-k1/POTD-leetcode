class Solution:

    def isPossible(self,arr,cap):
        std = 1
        allocated = 0

        for i in arr:
            if (i + allocated) <= cap:
                allocated += i
            else:
                allocated = i
                std += 1
        return std

    def splitArray(self, nums: list[int], k: int) -> int:
        n = len(nums)
        low = max(nums)
        high = sum(nums)
        sol = -1

        if k > n: return sol

        while low <= high:
            mid = low + (high - low)//2

            if self.isPossible(nums,mid) <= k:
                sol = mid
                high = mid - 1
            else:
                low = mid + 1
        return sol

        