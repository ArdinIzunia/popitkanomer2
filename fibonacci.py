while True:
    n_input = input("Введите количество чисел Фибоначчи: ")
    try:
        n = int(n_input)
        if n < 0:
            print("Ошибка: Количество чисел не может быть отрицательным. Введите целое положительное число.")
            continue
        break

    except ValueError:
        print("Ошибка: Ввод должен быть целым числом. Пожалуйста, попробуйте снова.")
if n <= 0:
    fib = []
elif n == 1:
    fib = [1]
else:
    fib = [1, 1]
    for i in range(2, n):
        next_fib = fib[-1] + fib[-2]
        fib.append(next_fib)

print("Первые", n, "чисел Фибоначчи:")
print(fib)