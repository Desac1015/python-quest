# Only the long words
# Lesson 5 - Python Quest

words = ["tree", "elephant", "cat", "python", "go"]

long_words = []

for word in words:
    if len(word) > 3:
        long_words.append(word)
print(long_words)
