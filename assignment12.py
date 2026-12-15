words = ["apple", "banana", "elephant", "cat", "computer"]

longest_word = max(words, key=lambda word: len(word))

print("Longest word:", longest_word)