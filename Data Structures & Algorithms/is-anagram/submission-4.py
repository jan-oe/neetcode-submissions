class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cnt_s, cnt_t = defaultdict(int), defaultdict(int)
        for i in s:
            cnt_s[i] += 1
        for j in t:
            cnt_t[j] += 1
        return cnt_s == cnt_t