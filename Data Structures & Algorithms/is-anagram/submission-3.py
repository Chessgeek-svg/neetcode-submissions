class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        technically_o_1_s = {}
        technically_o_1_t = {}

        for i in range(len(s)):
            technically_o_1_s[s[i]] = technically_o_1_s.get(s[i], 0) + 1
            technically_o_1_t[t[i]] = technically_o_1_t.get(t[i], 0) + 1
        return technically_o_1_t == technically_o_1_s