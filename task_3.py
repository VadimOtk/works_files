files = ['resource/file1.txt', 'resource/file2.txt', 'resource/file3.txt']
contents = []

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        contents.append(f.read())

result = ""
for i in range(len(contents)):
    result += f"=== Содержимое file{i + 1}.txt ===\n"
    result += contents[i]

    if i < len(contents) - 1:
        result += "\n"
        result += "\n"

with open('resource/combined.txt', 'w', encoding='utf-8') as f:
    f.write(result)