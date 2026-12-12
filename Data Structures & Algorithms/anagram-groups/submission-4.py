class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for i, s in enumerate(strs):
            cnt = [0]*26
            for c in s:
                idx = ord(c) - ord('a')
                cnt[idx] += 1
            tpl = tuple(cnt)
            res[tuple(cnt)] += [s]
        return list(res.values())