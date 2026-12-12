class Solution:

    def encode(self, strs: List[str]) -> str:
        l = {s: len(s) for s in strs}
        parts = []
        for s in strs:
            parts.append(f"{l[s]}#{s}")
        return "".join(parts)
        
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            decoded.append(s[j+1:j+1+length])
            i = j + length + 1
        return decoded