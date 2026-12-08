class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict, t_dict = defaultdict(int), defaultdict(int)
        for i in s:
            s_dict[i] += 1
        for j in t:
            t_dict[j] += 1
        return s_dict == t_dict
        