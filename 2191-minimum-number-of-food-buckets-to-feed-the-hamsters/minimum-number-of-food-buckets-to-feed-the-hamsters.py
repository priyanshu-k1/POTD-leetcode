class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        cnt = idx = 0
        
        while idx < n:
            if hamsters[idx] == "H":
                if (idx+1) < n and hamsters[idx+1] == ".":
                    cnt += 1
                    idx += 3
                elif (idx-1) >= 0 and hamsters[idx-1] == ".":
                    cnt += 1
                    idx += 1
                else:
                    return -1
            else:
                idx += 1
        return cnt