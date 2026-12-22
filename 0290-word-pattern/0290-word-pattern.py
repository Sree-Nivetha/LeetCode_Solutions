class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s = s.split()
        if len(pattern) != len(s):
            return False
            
        pattern_dict = {}
        for i in range(len(pattern)):
            if pattern[i] in pattern_dict:
                if pattern_dict[pattern[i]] == s[i]:
                    continue
                else:
                    return False
            else:
                if s[i] in pattern_dict.values():
                     return False
                pattern_dict[pattern[i]] = s[i]

        else:
            return True