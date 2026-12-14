class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            s = s + i + '₹'
        return s

    def decode(self, s: str) -> List[str]:
        sar = []
        s1 = "" 
        for i in range(len(s)):
            if s[i] == '₹':
                sar.append(s1)
                s1 = ""
            else:
                s1 = s1 +  s[i]
        return sar

