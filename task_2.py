search_word = input("Введите слово для поиска: ")

with open('resource/text.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

count = 0
line_numbers = []
search_word_lower = search_word.lower()

for i in range(len(lines)):
    line = lines[i]
    line_lower = line.lower()

    if search_word_lower in line_lower:
        count += line_lower.split().count(search_word_lower)
        line_numbers.append(i + 1)

if count > 0:
    print(f"Слово найдено!")
    print(f"Количество встреч: {count}")
    print(f"Номера строк: {line_numbers}")
else:
    print("Слово не найдено")

with open('resource/search_results.txt', 'w', encoding='utf-8') as f:
    f.write(f"Слово: {search_word}\n")
    f.write(f"Найдено: {'Да' if count > 0 else 'Нет'}\n")
    f.write(f"Количество: {count}\n")
    f.write(f"Строки: {line_numbers}")