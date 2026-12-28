class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * n
        for i in range(n):
            if lights[i] > 0:
                L = max(0, i - lights[i])
                R = min(n - 1, i + lights[i])

                diff[L] += 1
                if R + 1 < n:
                    diff[R + 1] -= 1

        cum_sum = 0
        result = 0

        for i in range(n):
            cum_sum += diff[i]

            if cum_sum == 0:
                result += 1
                cum_sum += 1

                R = min(n - 1, i + 2)
                if R + 1 < n:
                    diff[R + 1] -= 1

        return result