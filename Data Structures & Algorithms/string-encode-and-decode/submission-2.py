class Solution:
    
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            lenStr = len(s)
            res += str(lenStr) + "#" + s
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            end = j + 1 + length
            res.append(s[j + 1:end])
            i = end
        return res

