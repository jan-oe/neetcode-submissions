class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for s in strs:
            encoded += '{}#{}'.format(len(s), s)
        print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        l = "0"
        res = []
        i = 0
        while i < len(s):
            if s[i] == '#':
                l = int(l)
                ns = "" + s[i+1:i+l+1]
                res.append(ns)
                i = i+l
                l = "0"
            else:
                l += s[i]
                print(l)
            i+=1
        return res


