class Reverse:
    def __init__(self, word):
        self.word = word

    def reverse(self):
        return self.word[::-1]

word = input("Enter a word: ")
r = Reverse(word)
print("Reversed word:", r.reverse())