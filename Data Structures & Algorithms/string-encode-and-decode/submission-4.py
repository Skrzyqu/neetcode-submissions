class Solution:

    def encode(self, strs: List[str]) -> str:
        encodeString = ""
        for text in strs:
            lt = len(text)
            encodeString = encodeString + str(lt) + "#" + text
        print(encodeString)
        return encodeString

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while(s):
            if s[i] == "#" and s[:i].isdigit():
                print(s[i+1:i+1+int(s[:i])])
                result.append(s[i+1:i+1+int(s[:i])])
                s = s[i+1+int(s[:i]):]
                i=0
            else:
                i+=1
        return result