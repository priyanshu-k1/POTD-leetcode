class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mp ={}
        sol = []
        for i in arr:
            if i not in mp:
                mp[i] = 1
            else:
                mp[i] += 1
        for key,val in mp.items():
            if val == 1:
                sol.append(key)
        idx = k - 1
        n = len(sol)
        if idx < n :
            return sol[idx]
        return ""
        