class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False;
        Counter = {}
        for i in range(len(s)):
            Counter[s[i]] = 1 + Counter.get(s[i],0)
            Counter[t[i]] = Counter.get(t[i],0) - 1
        for c in Counter:
            if Counter[c] != 0:
                return False
        return True