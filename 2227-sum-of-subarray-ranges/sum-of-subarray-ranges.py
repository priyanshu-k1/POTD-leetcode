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
    def nlr(self,arr,n):
        stk = []
        res = [0]*n
        for i in range(n-1,-1,-1):
            while not(not stk) and arr[stk[-1]] < arr[i]:
                stk.pop()
            res[i] = stk[-1] if stk else n
            stk.append(i)
        return res
    def nll(self,arr,n):
        stk = []
        res = [0]*n
        for i in range(n):
            while not(not stk) and arr[stk[-1]] <= arr[i]:
                stk.pop()
            res[i] = stk[-1] if stk else -1
            stk.append(i)
        return res


    def calculate(self,arr,n,NSR,NSL) -> int:
        cnt = 0
        for i in range(n):
            cnt += ( (i - NSL[i]) * (NSR[i] - i) )*arr[i]
        return cnt
    
    

    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        mins = self.calculate(nums,n,self.nsr(nums,n),self.nsl(nums,n)) 
        maxs = self.calculate(nums,n,self.nlr(nums,n),self.nll(nums,n)) 
        return maxs-mins
        
        