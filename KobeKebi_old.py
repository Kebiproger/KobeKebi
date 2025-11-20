import random

scores = 0
wrong = 0

def diap():
            def diap1():
                 global ot, do
                 while True:
                    try:
                        ot, do  = input('\nВведите диапазон первого числа:').strip().split()
                        ot, do = int(ot), int(do)

                        if ot > do:
                                print('\nВторое значение должно быть больше или равно первому значению!')
                                diap1()
                    except ValueError:
                            print('\nПишите через пробел.Пример:"10 90"')
                            diap1()
                    break

            def diap2():
                 while True:
                    try:
                        global ot2, do2
                        ot2, do2  = input('Введите диапазон второго числа:').strip().split()
                        ot2, do2 = int(ot2), int(do2)

                        if ot2 > do2:
                            print('\nВторое значение должно быть больше или равно первому значению!')
                            diap2()
                    except ValueError:
                            print('\nПишите через пробел.Пример:"10 90"\n')
                            continue
                    break

            diap1()
            diap2()
while True:
    try:
        choice = int(input('Что вы хотите?1-Делить.2-Умножать.\nВаш выбор:'))
    except ValueError:
         print('\nПишите 1 или 2!!\n')
         continue
    if choice == 1 or choice == 2:
        diap()
        break
    else:
         continue

if choice == 1:
    while True:
            if ot < ot2 and do < do2:
                print('\nПервое число должно быть больше второй.')
                diap()
            else:
                try:
                    num1,num2 = random.randint(ot,do), random.randint(ot2,do2)
                    if num1 % num2 == 0:
                        answer = int(input(f'{num1}:{num2}='))
                        if answer == num1 / num2:
                            scores += 1
                            print(f'Правильно! У вас {scores} очков и {wrong} ошибок.\n')
                        else:
                            wrong += 1
                            print(f'Неправильно!Ответ:{num1 // num2:,}. У вас {scores} очков и {wrong} ошибок\n')
                except ValueError:
                    print(f'Пишите числа!А ответ:{num1 // num2}.\n')
elif choice == 2:
    while True:
            try:
                num1,num2 = random.randint(ot,do), random.randint(ot2,do2)
                answer = int(input(f'{num1}x{num2}='))
                if answer == num1 * num2:
                    scores += 1
                    print(f'Правильно! У вас {scores} очков и {wrong} ошибок.\n')
                else:
                    wrong += 1
                    print(f'Неправильно!Ответ:{num1 * num2:,}. У вас {scores} очков и {wrong} ошибок\n')
            except ValueError:
                print(f'Пишите числа!А ответ:{num1 * num2}.\n')