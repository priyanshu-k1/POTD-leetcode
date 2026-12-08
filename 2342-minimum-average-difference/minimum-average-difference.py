class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0] * n
        prefix[0] = nums[0]
        for i in range(1, n):
            prefix[i] = prefix[i - 1] + nums[i]
            
        minDiff = float("inf")
        ans = -1
        for i in range(n):
            left = prefix[i] // (i + 1)
            right = 0 if i == n - 1 else (prefix[-1] - prefix[i]) // (n - i - 1)
            diff = abs(left - right)
            
            if diff < minDiff:
                minDiff = diff
                ans = i
                
        return ans