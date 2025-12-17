ticket = input("Введите шестизначный номер билета: ")





if len(ticket) != 6:


    print("Ошибка: нужно ввести ровно 6 символов.")


else:


    try:


        first_half = sum(int(digit) for digit in ticket[:3])


        second_half = sum(int(digit) for digit in ticket[3:])





        if first_half == second_half:


            print("Счастливый билет! (Суммы равны)")


        else:


            print("Обычный билет.")





    except ValueError:


        print("Ошибка: Введенные символы должны быть цифрами (0-9).")