class Solution:
    def sortSentence(self, s: str) -> str:
        words = s.split(" ")
        n = len(words)
        result = [""] * n
        for word in words:
            dest = int(word[-1])-1
            result[dest] = word[:-1]
        return " ".join(result)