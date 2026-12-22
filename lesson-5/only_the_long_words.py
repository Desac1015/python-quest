# Only the long words
# Lesson 5 - Python Quest

words = ["tree", "elephant", "cat", "python", "go"]

long_words = []

for i in words:
    if len(i) > 3:
        long_words.append(i)
print(long_words)
