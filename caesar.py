text = input("Введите строку: ")
while True:
    try:
        k = int(input("Введите сдвиг (целое число): "))
        break
    except ValueError:
        print("Ошибка: Сдвиг должен быть целым числом.")

result = ""
for char in text:
    if char.isalpha():
        start = ord('A') if char.isupper() else ord('a')
        char_index = ord(char) - start
        shifted_index = (char_index + k) % 26
        shifted_char_code = start + shifted_index

        result += chr(shifted_char_code)
    else:
        result += char

print("Зашифрованный текст:", result)
