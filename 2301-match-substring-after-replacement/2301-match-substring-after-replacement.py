class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        substrings = []
        mapping = {}
        for old, new in mappings:
            if old not in mapping:
                mapping[old] = set()
            mapping[old].add(new)
        for i in range(len(s) - len(sub) + 1):
            substrings.append(s[i:i+len(sub)])
        for i in range(len(substrings)):
            string = substrings[i]
            count = 0
            for j in range(len(sub)):
                if sub[j] == string[j]:
                    count += 1
                elif string[j] in mapping.get(sub[j], set()):
                    count += 1
            if count == len(string):
                return True
        return False