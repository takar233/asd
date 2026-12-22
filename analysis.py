"""Лабораторна 2. Аналіз репозиторію. Варіант TODO."""
import re
import pandas as pd

# ---- параметри (змінюються на захисті) ----
PERIODS = [2009, 2017, 2020, 2026]   # межі періодів для категорій
TRUCK_THRESHOLDS = [0.3, 0.5, 0.7]
BIG_COMMIT = 1000                     # змінених рядків
EXCLUDE_BOTS = True
SEED = 2026

commits = pd.read_csv('commits.csv', parse_dates=['date'])
tags = pd.read_csv('tags.csv', parse_dates=['date'])
ownership = pd.read_csv('ownership.csv')
evidence = pd.read_csv('evidence.csv')

# R1. Продукт і якість: які сліди знайдено? (кожен відкрити вручну)
# TODO

# R2. Релізи: скільки тегів за SemVer, які переходи, які паузи?
# TODO

# R3. Еволюція: як змінювався розмір за релізами і темп комітів за роками?
# TODO

# R4. Люди: наскільки зосереджено внесок, який фактор автобуса для трьох порогів?
# TODO

# R5. Процес і зміни: злиття за роками, категорії за періодами
# TODO

# Вибірка для sample30.md: 30 комітів без злиттів; повідомлення читай локально: git show --stat ХЕШ
sample = commits[commits['merge'] == 0].sample(30, random_state=SEED)
print(sample[['hash', 'date', 'category']])
