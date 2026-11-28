class Solution:
    def sortSentence(self, s: str) -> str:
        sentence = []
        for word in s.split(" "):
            sentence.append((int(word[-1]), word[:-1]))
        sentence.sort()
        result = []
        for word in sentence:
            result.append(word[1])
        return " ".join(result)