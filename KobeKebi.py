import random

class Num:
    def __init__(self):
        pass
    def get_range(self):
        while True:
            try:
                self.__ot, self.__do  = input('\nВведите диапазон числа.(Пример:"10-90"):').strip().split("-")
                self.__ot, self.__do = int(self.__ot), int(self.__do)

                if self.__ot > self.__do:
                    print('\nВторое значение должно быть больше или равно первому значению!')
            except ValueError:
                    print('\nПишите через пробел.Пример:"10-90"')
            break
    def get_value(self):
         return random.randint(self.__ot,self.__do)



scores = 0
wrong = 0
def check_proposition(proposition, calculation):
    global scores, wrong
    if proposition is True:
        scores += 1
        print(f'Правильно! У вас {scores} очков и {wrong} ошибок.\n')
    else:
        wrong += 1
        print(f'Неправильно!Ответ:{calculation}. У вас {scores} очков и {wrong} ошибок\n')

def local_input():
    global choice
    
    while True:
        symbol= ":" if choice == 1 else "*"
        user_text = input(f"{num1}{symbol}{num2}=")
    
        if user_text.lower() == "exit":
            make_choice()
            return None
        
        try:
            answer = int(user_text)
            return answer

        except ValueError:
            if choice == 1:
                print(f"Пишите числа! А ответ:{num1//num2}")
            elif choice == 2:
                print(f"Пишите числа! А ответ:{num1*num2}")


def make_choice():
    global choice

    while True: # While True тоесть пока не будет четкого выбра
        try:
            choice = int(input('Что вы хотите?1-Делить.2-Умножать.\nВаш выбор:'))
            break
        except ValueError:
            print('\nПишите 1 или 2!!\n')


make_choice()
num_obj1 = Num()
num_obj2 = Num()

num_obj1.get_range()
num_obj2.get_range()

while True:
    num2=num_obj2.get_value()
    num1=num_obj1.get_value()
    if choice == 1:
        temp=0
        if num1 < num2:
            temp = num2
            num2 = num1
            num1 = temp
        if num1 % num2 == 0:
            answer = local_input()
            if answer is not None:
                check_proposition(answer==num1//num2, num1//num2)
            else:
                num_obj1.get_range()
                num_obj2.get_range()
    elif choice == 2:
        answer = local_input()
        if answer is not None:
            check_proposition(answer == num1*num2, num1 * num2)
        else:
            num_obj1.get_range()
            num_obj2.get_range()