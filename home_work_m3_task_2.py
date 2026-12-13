import random

def get_numbers_ticket(min, max, quantity):    # перебираємо умови на відповідність умов завдання якщо введені значення адекватні
    while True:
        if min < 1 or min >= 1000:
            print(f'значення "min" не в порядку, функція поверне порожній список')
            return []                          # особливого нічого не придумував - порожній список...
        elif max < min or max > 1000:
            print(f'значення "max" не в порядку, функція повертає порожній список')
            return []
# elif quantity not in range(min, max + 1):    # відповдіно зауважень ментора - виправив неправильне виконання занотувавши зайву умову
#     print(f'функція повертає список порожнім, значення "quantity" не відповідає вимогам')
#     return []
        else:                                  # якщо по умовам задачі все ок повертаємо відсортовану множину із рандомними числами
            return sorted(set(random.sample(range(min, max + 1), quantity))) 
try:                                           # якщо користувач вводить щось тіпа @$%&*! - я його до функції не пущу
    min = int(input("Enter the minimum number (1-1000): "))
    max = int(input("Enter the maximum number (1-1000): "))
    quantity = int(input("Enter the number of tickets to generate: "))
except ValueError, NameError, TypeError:       # у випадку float, чи будь чого крім integer також не пущу...
    print(f'функцію немає сенсу запускати, я очікую цілі числа... щось не так із введеними значеннями, тримай заглушку')
    ticket = []

ticket = get_numbers_ticket(min, max, quantity)     
print(ticket)