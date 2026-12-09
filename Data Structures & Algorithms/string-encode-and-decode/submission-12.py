class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join(['{}#{}'.format(len(s), s) for s in strs])
    
    def decode(self, s: str) -> List[str]:
        res = []
        l = ''
        i = 0
        while i < len(s):
            if s[i] == '#':
                l = int(l)
                res.append(s[i+1:i+1+l])
                i = i + 1 + l
                l = ''
                if i >= len(s):
                    return res
            l += s[i]
            i += 1
        return res     
