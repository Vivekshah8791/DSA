class Solution:
    def replaceDigits(self, s: str) -> str:
        chars=list(s)
        i=1
        while i<len(s):
            asci=ord(s[i-1])+int(s[i])
            new_char=chr(asci)
            chars[i]=new_char
            i+=2
        return "".join(chars)