class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join(['{}#{}'.format(len(i), i) for i in strs])

    def decode(self, s: str) -> List[str]:
        print(s)
        if s == "":
            return []
        res = []
        l = ""
        i = 0
        while i < len(s):
            if s[i] == '#':
                if l == '0':
                    res += [""]
                    l == ""
                    i += 1
                    continue
                l = int(l)
                res += [s[i+1:i+l+1]]
                i += l+1
                l = ""
            else:
                l += s[i]
                i += 1
        return res
