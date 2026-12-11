def filter_words(words, n):

    new = []
    
    for i in range(len(words)):
        if len(words[i]) >= n:
            new.append(words[i])
    
    return new

words = ["cat", "elephant", "dog", "python", "hi"]
n = 4
result = filter_words(words, n)
print(result)