import random as rnd
import csv

# БАЗОВАЯ ТАБЛИЦА (из документа)
consoles = [
    ["Atari 2600","Atari","Домашняя",2,1977,1.19,0.000128],
    ["Famicom","Nintendo","Домашняя",3,1983,1.79,0.002],
    ["Sega Master System","Sega","Домашняя",3,1985,4,0.008],
    ["PC Engine","NEC","Домашняя",4,1987,7.16,0.008],
    ["Sega Mega Drive","Sega","Домашняя",4,1988,7.6,0.064],
    ["Game Boy","Nintendo","Портативная",4,1989,4.2,0.008],
    ["PlayStation","Sony","Домашняя",5,1994,33.86,2],
    ["Nintendo 64","Nintendo","Домашняя",5,1996,93.75,4],
    ["Dreamcast","Sega","Домашняя",6,1998,200,16],
    ["PlayStation 2","Sony","Домашняя",6,2000,294.9,32],
    ["Xbox","Microsoft","Домашняя",6,2001,733,64],
    ["Xbox 360","Microsoft","Домашняя",7,2005,3200,512],
    ["PlayStation 4","Sony","Домашняя",8,2013,3200,8000],
    ["Nintendo Switch","Nintendo","Гибридная",8,2017,1020,4000],
    ["PlayStation 5","Sony","Домашняя",9,2020,3500,16000],
]

developers = ["Sony","Microsoft","Nintendo","Sega","NEC","Atari"]
types = ["Домашняя","Портативная","Гибридная"]

# Функции случайных вариаций
def vary(value, percent):
    return value * rnd.uniform(1-percent, 1+percent)

def generate_row(base):
    name, dev, typ, gen, year, cpu, ram = base
    
    return [
        name + " clone",
        rnd.choice(developers),
        rnd.choice(types),
        gen + rnd.choice([-1,0,0,0,1]),
        int(vary(year, 0.03)),
        round(vary(cpu, 0.25), 2),
        round(vary(ram, 0.40), 3)
    ]

# СКОЛЬКО строк генерировать
DATASET_SIZE = 5000

dataset = []

for _ in range(DATASET_SIZE):
    base = rnd.choice(consoles)
    dataset.append(generate_row(base))

# Сохранение CSV
with open("console_dataset.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "Название","Разработчик","Тип",
        "Поколение","Год","Частота CPU","ОЗУ"
    ])
    writer.writerows(dataset)

print("Датасет создан: console_dataset.csv")
