class Solution:
    def shift(self,ch,i):
        i = int(i)
        ans = ord(ch) + i
        return chr(ans)
    def replaceDigits(self, s: str) -> str:
        word = [x for x in s]
        for i in range(1,len(word),2):
            if not word[i].isalpha():
                word[i] = self.shift(word[i-1],word[i])
        return "".join(word)

        