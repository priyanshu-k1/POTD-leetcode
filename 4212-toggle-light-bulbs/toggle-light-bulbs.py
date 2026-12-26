class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mp = {}
        sol = []
        for i in bulbs:
            if i in mp:
                mp[i] += 1
            else:
                mp[i] = 1
        for key,val in mp.items():
            if val%2 != 0:
                sol.append(key)
        return [] if not sol else sorted(sol)
        