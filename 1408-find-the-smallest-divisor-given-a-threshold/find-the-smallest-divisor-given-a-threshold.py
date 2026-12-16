from math import ceil
class Solution:
    def findDivisor(self,arr,val):
        sums = 0
        for i in arr:
            sums += ceil(i/val)
        return sums
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low = 1
        high = max(nums)
        sol = float('inf')

        while low <= high:
            mid = low + (high - low)//2
            if self.findDivisor(nums,mid) <= threshold:
                sol = min(sol,mid)
                high = mid - 1
            else:
                low = mid + 1
        return sol
        