print('Кейс задача №2 (2.2.)')

print('')
print('Стилистическое преобразование чисел')
# Программа, которая запрашивает у пользователя последовательно день его рождения, месяц и год
print('Введите ваш день рождения')

day = int(input('Введите день: '))
month = int(input('Введите месяц: '))
year = int(input('Введите год: '))

print('Ваша дата рождения:', day, month, year)

# Функция, которая определяет какому дню недели соответствует эта дата
from datetime import datetime


def day_week(day, month, year):
    data = datetime(year, month, day)
    day_week_num = data.weekday()

    list_day = ['понедельник', 'вторник', 'среда', 'четверг', 'пятница', 'суббота', 'воскресение']
    return list_day[day_week_num]


day = day_week(day, month, year)

print(f'Вы родились в {day}')


# Функция которая определяет високосный был это год или нет
def is_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False


if is_leap_year(year):
    print(f'{year} год был високосным')
else:
    print(f'{year} год не был високосным')


# Функция, которая определяет сколько сейчас лет пользователю

def calculateAge():
    print('Введите сегодняшнюю дату')  # перестал работать модуль datatime
    todayDay = int(input('Введите день: '))
    todayMonth = int(input('Введите месяц: '))
    todayYear = int(input('Введите год: '))

    age = todayYear - year

    # проверка на день рождения
    if todayMonth < month:
        age = age - 1
    elif todayMonth == month:
        if todayDay < day:
            age = age - 1
    return age


age = calculateAge()

print(f'Вам сейчас {age} лет')


# Вывод в консоль даты рождения пользователя в формате дд мм гггг
# Не получилось сделать
