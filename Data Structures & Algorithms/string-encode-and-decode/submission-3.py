class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            length = len(s)
            len_s = str(length//100) + str(length//10%10) + str(length%10)
            encoded_str += len_s + s
        return encoded_str

    def decode(self, s: str) -> List[str]:
        i = 0
        decoded = []
        while i+3 <= len(s):
            length = int(s[i:i+3])
            i+=3
            if i+length <= len(s):
                if length == 0:
                    decoded.append("")
                else:
                    decoded.append(s[i:i+length])
            i+=length
        return decoded
