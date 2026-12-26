class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulb = [False]*101
        sol = []
        for i in bulbs:
            bulb[i] = not bulb[i]
        for i in range(101):
            if bulb[i]:
                sol.append(i)
        return sol
        