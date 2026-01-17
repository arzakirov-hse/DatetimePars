'''
Печатные газеты использовали свой формат дат для каждого выпуска.
Для каждой газеты из списка напишите формат указанной даты для перевода
в объект datetime:

The Moscow Times - Wednesday, October 2, 2002
The Guardian - Friday, 11.10.13
Daily News - Thursday, 18 August 1977
'''

from datetime import datetime
# Шаблоны для парсинга даты
date_templates = [
    "%A, %B %d, %Y",   # The Moscow Times
    "%A, %d.%m.%y",    # The Guardian
    "%A, %d %B %Y"     # Daily News
]
parse_date = None # распознанная дата
inpute_date = input('Введите дату в формате The Moscow Times или The Guardian: ')

# Парсинг
for template in date_templates:
  try:
    parse_date = datetime.strptime(inpute_date, template)
    break
  except ValueError:
    pass

#Вывод результата
if parse_date:
    print(parse_date)
else:
    print("Ошибка: введённая дата не соответствует указанным форматам")