class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words= s.split()
        if len(words)!=len(pattern):
            return False
        picks={}
        seen={}
        for i in range(len(pattern)):
            char=pattern[i]
            word=words[i]
            if char in picks:
                if picks[char]==word:
                    continue
                return False
            else:
                if word in seen:
                    return False
                picks[char]=word
                seen[word]=char
        return True
