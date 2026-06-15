with open('resource/words.txt', 'r', encoding='utf-8') as f:
    words = [line.strip() for line in f if line.strip()]

sorted_alpha = sorted(words)
with open('resource/sorted_alphabetically.txt', 'w', encoding='utf-8') as f:
    for word in sorted_alpha:
        f.write(word + '\n')

sorted_length = sorted(words, key=len)
with open('resource/sorted_by_length.txt', 'w', encoding='utf-8') as f:
    for word in sorted_length:
        f.write(word + '\n')

sorted_reverse = sorted(words, reverse=True)
with open('resource/sorted_reverse.txt', 'w', encoding='utf-8') as f:
    for word in sorted_reverse:
        f.write(word + '\n')