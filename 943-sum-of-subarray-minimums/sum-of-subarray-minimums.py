class Solution:
    def nsl(self,arr,n):
        stk = []
        res = [0]*n
        for i in range(n):
            while not(not stk) and arr[stk[-1]] >= arr[i]:
                stk.pop()
            res[i] = stk[-1] if stk else -1
            stk.append(i)
        return res
    def nsr(self,arr,n):
        stk = []
        res = [0]*n
        for i in range(n-1,-1,-1):
            while not(not stk) and arr[stk[-1]] > arr[i]:
                stk.pop()
            res[i] = stk[-1] if stk else n
            stk.append(i)
        return res
    def sumSubarrayMins(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        NSR = self.nsr(arr,n)
        NSL = self.nsl(arr,n)
        cnt = 0
        for i in range(n):
            cnt += ( (i - NSL[i]) * (NSR[i] - i) )*arr[i]
        return cnt%MOD

        