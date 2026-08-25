def high(s: str) -> str:
    def word_score(word: str) -> int:
        return sum(ord(char) - 96 for char in word)

    return max(s.split(), key=word_score)