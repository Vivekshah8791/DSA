class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        news=""
        for ch in words:
            news+=ch
            if news==s:
                return True
        return False