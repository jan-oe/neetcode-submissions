class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        for i in range(len(strs)):
            if strs[i] == "":
                strs[i] = "♫"
        return "♩".join(strs)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        split = s.split("♩")
        for i in range(len(split)):
            if split[i] == "♫":
                split[i] = ""
        return split