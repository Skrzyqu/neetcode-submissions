class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # letters = []
        # diff = len(s) - len(t)
        # if(diff == 0):
        #     for letter in s:
        #         letters.append(letter)
        #     for letter in t:
        #         if letter in letters:
        #             letters.remove(letter)
        #     if len(letters) == 0:
        #         return True
        # return False

        if len(s) != len(t):
            return False

        countS, countT = {}, {}
        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i],0)
            countT[t[i]] = 1 + countT.get(t[i],0)
        if countS == countT:
            return True
        else:
            return False
