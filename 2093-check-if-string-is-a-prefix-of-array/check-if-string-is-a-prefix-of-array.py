class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        pre = ""
        for ch in words:
            pre += ch
            if pre == s:
                return True
            if len(pre) >= len(s):
                return False
        return False
        