'''
Печатные газеты использовали свой формат дат для каждого выпуска. Для каждой газеты из списка напишите формат указанной даты для перевода в объект datetime:
'''

from datetime import datetime

# Шаблоны для парсинга даты
date_templates = [
    "%A, %B %d, %Y",   # The Moscow Times
    "%A, %d.%m.%y"     # The Guardian
]
parse_date = None # распознанная дата
inpute_date = input('Введите дату в формате The Moscow Times или The Guardian: ')
