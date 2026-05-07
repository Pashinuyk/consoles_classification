import sqlite3


def seed_if_empty(connection: sqlite3.Connection):
    if connection.execute("SELECT COUNT(*) FROM console_types").fetchone()[0] > 0:
        return

    _insert_console_types(connection)
    _insert_properties(connection)
    _insert_property_values(connection)


def _insert_console_types(connection):
    names = [
        "Atari 2600", "Famicom", "Sega Master System", "PC Engine", 
        "Sega Mega Drive", "Game Boy", "Super Famicom", "Game Gear", 
        "PlayStation", "Sega Saturn", "PC-FX", "Nintendo 64", 
        "Dreamcast", "PlayStation 2", "Game Boy Advance", "Xbox", 
        "Nintendo GameCube", "PlayStation Portable", "Nintendo DS", "Xbox 360", 
        "PlayStation 3", "Xbox One", "PlayStation 4", "Nintendo Switch",
        "PlayStation 5", "Xbox Series X/S", "Nintendo Switch 2",
      #  "Лиственница", "Сосна обыкновенная", "Ель", "Кедр", "Пихта сибирская",
      #  "Граб", "Акация белая", "Груша", "Дуб", "Клён",
      #  "Ясень обыкновенный", "Бук", "Вяз", "Берёза", "Орех",
      #  "Ольха", "Осина", "Липа", "Ива",
    ]
    for name in names:
        connection.execute("INSERT INTO console_types(name) VALUES(?)", (name,))


def _insert_properties(connection):
    connection.execute("INSERT INTO properties(name, type) VALUES('Разработчик', 'categorical')")
    connection.execute("INSERT INTO properties(name, type) VALUES('Тип', 'categorical')")
    connection.execute("INSERT INTO properties(name, type) VALUES('Поколение', 'int_numeric')")
    connection.execute("INSERT INTO properties(name, type) VALUES('Год выпуска', 'int_numeric')")
    connection.execute("INSERT INTO properties(name, type) VALUES('Тактовая частота процессора', 'numeric')")
    connection.execute("INSERT INTO properties(name, type) VALUES('Оперативная память', 'numeric')")
#    connection.execute("INSERT INTO properties(name, type) VALUES('Плотность', 'numeric')")
#    connection.execute("INSERT INTO properties(name, type) VALUES('Твёрдость', 'numeric')")
#    connection.execute("INSERT INTO properties(name, type) VALUES('Стабильность', 'numeric')")
#    connection.execute("INSERT INTO properties(name, type) VALUES('Цвет', 'categorical')")

    connection.execute("INSERT INTO int_numeric_ranges(property_id, min_value, max_value) SELECT id, 1, 9 FROM properties WHERE name='Поколение'")
    connection.execute("INSERT INTO int_numeric_ranges(property_id, min_value, max_value) SELECT id, 1970, 2050 FROM properties WHERE name='Год выпуска'")
    connection.execute("INSERT INTO numeric_ranges(property_id, min_value, max_value) SELECT id, 0, 5000 FROM properties WHERE name='Тактовая частота процессора'")
    connection.execute("INSERT INTO numeric_ranges(property_id, min_value, max_value) SELECT id, 0, 32000 FROM properties WHERE name='Оперативная память'")

    developer_property_id = connection.execute("SELECT id FROM properties WHERE name='Разработчик'").fetchone()[0]
    devs = ["Sony", "Microsoft", "Nintendo", "Sega", "NEC", "Atari"]
    for dev in devs:
        connection.execute(
            "INSERT INTO categorical_values(property_id, value) VALUES(?,?)",
            (developer_property_id, dev)
        )

    type_property_id = connection.execute("SELECT id FROM properties WHERE name='Тип'").fetchone()[0]
    types = ["Домашняя", "Портативная", "Гибридная"]
    for type in types:
        connection.execute(
            "INSERT INTO categorical_values(property_id, value) VALUES(?,?)",
            (type_property_id, type)
        )        

    all_consoles = connection.execute("SELECT id FROM console_types").fetchall()
    all_props = connection.execute("SELECT id FROM properties").fetchall()
    for console in all_consoles:
        for prop in all_props:
            connection.execute(
                "INSERT INTO console_properties(console_id, property_id) VALUES(?,?)",
                (console["id"], prop["id"])
            )


def _insert_property_values(connection):
    dev_id = connection.execute("SELECT id FROM properties WHERE name='Разработчик'").fetchone()[0]
    type_id = connection.execute("SELECT id FROM properties WHERE name='Тип'").fetchone()[0]
    gen_id = connection.execute("SELECT id FROM properties WHERE name='Поколение'").fetchone()[0]
    release_id = connection.execute("SELECT id FROM properties WHERE name='Год выпуска'").fetchone()[0]
    clock_id = connection.execute("SELECT id FROM properties WHERE name='Тактовая частота процессора'").fetchone()[0]
    ram_id = connection.execute("SELECT id FROM properties WHERE name='Оперативная память'").fetchone()[0]

    numeric_data = [ 
        ("Atari 2600", "Atari", "Домашняя", 2, 1977, 1.19, 0.000128),
        ("Famicom", "Nintendo", "Домашняя", 3, 1983, 1.79, 0.002),
        ("Sega Master System", "Sega", "Домашняя", 3, 1985, 4, 0.008),
        ("PC Engine", "NEC", "Домашняя", 4, 1987, 7.16, 0.008),
        ("Sega Mega Drive", "Sega", "Домашняя", 4, 1988, 7.6, 0.064),
        ("Game Boy", "Nintendo", "Портативная", 4, 1989, 4.2, 0.008),
        ("Super Famicom", "Nintendo", "Домашняя", 4, 1990, 3.58, 0.128),
        ("Game Gear", "Sega", "Портативная", 4, 1990, 3.5, 0.008),
        ("PlayStation", "Sony", "Домашняя", 5, 1994, 33.86, 2),
        ("Sega Saturn", "Sega", "Домашняя", 5, 1994, 28.6, 2),
        ("PC-FX", "NEC", "Домашняя", 5, 1994, 21.475, 2),
        ("Nintendo 64", "Nintendo", "Домашняя", 5, 1996, 93.75, 4),
        ("Dreamcast", "Sega", "Домашняя", 6, 1998, 200, 16),
        ("PlayStation 2", "Sony", "Домашняя", 6, 2000, 294.9, 32),
        ("Game Boy Advance", "Nintendo", "Портативная", 6, 2001, 16.78, 0.288),
        ("Xbox", "Microsoft", "Домашняя", 6, 2001, 733, 64),
        ("Nintendo GameCube", "Nintendo", "Домашняя", 6, 2001, 486, 24),
        ("PlayStation Portable", "Sony", "Портативная", 7, 2004, 222, 32),
        ("Nintendo DS", "Nintendo", "Портативная", 7, 2004, 67, 4),
        ("Xbox 360", "Microsoft", "Домашняя", 7, 2005, 3200, 512),
        ("PlayStation 3", "Sony", "Домашняя", 7, 2006, 3200, 256),
        ("Xbox One", "Microsoft", "Домашняя", 8, 2013, 1750, 8000),
        ("PlayStation 4", "Sony", "Домашняя", 8, 2013, 1600, 8000),
        ("Nintendo Switch", "Nintendo", "Гибридная", 8, 2017, 1020, 4000),
        ("PlayStation 5", "Sony", "Домашняя", 9, 2020, 3500, 16000),
        ("Xbox Series X/S", "Microsoft", "Домашняя", 9, 2020, 3500, 16000),
        ("Nintendo Switch 2", "Nintendo", "Гибридная", 9, 2025, 2040, 8000),
    ]
        #("Лиственница", 550, 620, 3.0, 3.5, 3.0, 4.0),
                 #   ("Сосна обыкновенная", 450, 520, 2.5, 3.0, 3.0, 4.0),
                #    ("Ель", 430, 480, 2.0, 2.5, 3.0, 4.0),
                 #   ("Кедр", 390, 450, 1.5, 2.0, 2.0, 3.0),
                #    ("Пихта сибирская", 370, 430, 1.5, 2.0, 2.0, 3.0),
                #    ("Граб", 750, 850, 6.5, 7.5, 3.0, 4.0),
                #    ("Акация белая", 730, 800, 5.5, 6.5, 3.0, 4.0),
                #    ("Груша",  650, 730, 5.0, 6.0, 4.0, 5.0),
               #     ("Дуб", 650, 720, 3.5, 4.5, 3.0, 4.0),
               #     ("Клён", 600, 700, 4.0, 5.0, 3.0, 4.0),
               #     ("Ясень обыкновенный", 650, 720, 4.5, 5.5, 3.0, 4.0),
              #      ("Бук", 620, 700, 4.0, 5.0, 2.0, 3.0),
              #      ("Вяз", 550, 640, 3.5, 4.5, 2.0, 3.0),
             #       ("Берёза",600, 670, 3.0, 3.5, 2.0, 3.0),
             #       ("Орех",  580, 680, 3.5, 4.5, 3.0, 4.0),
             #       ("Ольха", 430, 530, 2.0, 2.5, 3.0, 4.0),
             #       ("Осина", 430, 500, 1.5, 2.0, 3.0, 4.0),
             #       ("Липа", 390, 490, 1.5, 2.0, 3.0, 4.0),
             #       ("Ива", 420, 500, 2.0, 2.5, 2.0, 3.0), ]

    #
    for name, developer, type_name, gen, year, clock, ram in numeric_data:
     console_id = connection.execute("SELECT id FROM console_types WHERE name=?", (name,)).fetchone()[0]

     # Поколение (числовое)
     connection.execute(
        "INSERT INTO property_values(console_id, property_id, int_min_value, int_max_value, categorical_value) VALUES(?,?,?,?,NULL)",
        (console_id, gen_id, gen, gen)
     )

     # Год выпуска (числовое)
     connection.execute(
        "INSERT INTO property_values(console_id, property_id, int_min_value, int_max_value, categorical_value) VALUES(?,?,?,?,NULL)",
        (console_id, release_id, year, year+20)
     )

     # Тактовая частота (числовое)
     connection.execute(
        "INSERT INTO property_values(console_id, property_id, min_value, max_value, categorical_value) VALUES(?,?,?,?,NULL)",
        (console_id, clock_id, (clock-clock*0.3), (clock+clock*0.3))
     )

     # Оперативная память (числовое)
     connection.execute(
        "INSERT INTO property_values(console_id, property_id, min_value, max_value, categorical_value) VALUES(?,?,?,?,NULL)",
        (console_id, ram_id, (ram-ram*0.25), (ram+ram*0.25))
     )



    developer_data = {
      "Atari 2600": ["Atari", "NEC", "Microsoft"],
      "Famicom": ["Nintendo", "Atari", "NEC"],
      "Sega Master System": ["Sega", "Nintendo"],
      "PC Engine": ["NEC", "Nintendo", "Sega", "Microsoft"],
      "Sega Mega Drive": ["Sega", "Nintendo", "Microsoft", "NEC"],
      "Game Boy": ["Nintendo", "Sega", "Microsoft"],
      "Super Famicom": ["Nintendo", "Sega", "Sony"],
      "Game Gear": ["Sega", "Atari", "Microsoft"],
      "PlayStation": ["Sony", "Nintendo", "Sega"],
      "Sega Saturn": ["Sega", "Sony", "Microsoft"],
      "PC-FX": ["NEC", "Atari", "Sony"],
      "Nintendo 64": ["Nintendo", "Atari", "NEC"],
      "Dreamcast": ["Sega", "Sony", "NEC"],
      "PlayStation 2": ["Sony", "Microsoft", "Nintendo"],
      "Game Boy Advance": ["Nintendo", "NEC", "Atari"],
      "Xbox": ["Microsoft", "Sony"],
      "Nintendo GameCube": ["Nintendo", "Sega"],
      "PlayStation Portable": ["Sony", "Nintendo"],
      "Nintendo DS": ["Nintendo", "Sega", "NEC"],
      "Xbox 360": ["Microsoft", "Sega", "Atari"],
      "PlayStation 3": ["Sony", "Nintendo", "Sega"],
      "Xbox One": ["Microsoft", "Atari", "Sega"],
      "PlayStation 4": ["Sony", "Sega"],
      "Nintendo Switch": ["Nintendo", "Sega", "NEC"],
      "PlayStation 5": ["Sony", "Microsoft", "Sega"],
      "Xbox Series X/S": ["Microsoft", "Nintendo", "Atari"],
      "Nintendo Switch 2": ["Nintendo", "NEC", "Atari"],
                }

    for console_name, devs in developer_data.items():
        console_id = connection.execute("SELECT id FROM console_types WHERE name=?", (console_name,)).fetchone()[0]
        for dev in devs:
            connection.execute(
                "INSERT INTO property_values(console_id, property_id, min_value, max_value, categorical_value) VALUES(?,?,NULL,NULL,?)",
                (console_id, dev_id, dev)
            )   



    type_data = {
        "Atari 2600": ["Домашняя", "Портативная", "Гибридная"],
        "Famicom": ["Домашняя", "Портативная"],
        "Sega Master System": ["Домашняя"],
        "PC Engine": ["Домашняя", "Портативная"],
        "Sega Mega Drive": ["Домашняя", "Портативная"],
        "Game Boy": ["Портативная", "Домашняя"],
        "Super Famicom": ["Домашняя"],
        "Game Gear": ["Портативная", "Гибридная"],
        "PlayStation": ["Домашняя", "Портативная"],
        "Sega Saturn": ["Домашняя", "Гибридная"],
        "PC-FX": ["Домашняя"],
        "Nintendo 64": ["Домашняя"],
        "Dreamcast": ["Домашняя", "Портативная"],
        "PlayStation 2": ["Домашняя"],
        "Game Boy Advance": ["Портативная", "Гибридная"],
        "Xbox": ["Домашняя"],
        "Nintendo GameCube": ["Домашняя"],
        "PlayStation Portable": ["Портативная", "Домашняя", "Гибридная"],
        "Nintendo DS": ["Портативная", "Домашняя"],
        "Xbox 360": ["Домашняя", "Гибридная"],
        "PlayStation 3": ["Домашняя"],
        "Xbox One": ["Домашняя"],
        "PlayStation 4": ["Домашняя"],
        "Nintendo Switch": ["Гибридная", "Домашняя", "Портативная"],
        "PlayStation 5": ["Домашняя"],
        "Xbox Series X/S": ["Домашняя"],
        "Nintendo Switch 2": ["Гибридная", "Домашняя", "Портативная"],
    }

    for console_name, types in type_data.items():
        console_id = connection.execute("SELECT id FROM console_types WHERE name=?", (console_name,)).fetchone()[0]
        for type in types:
            connection.execute(
                "INSERT INTO property_values(console_id, property_id, min_value, max_value, categorical_value) VALUES(?,?,NULL,NULL,?)",
                (console_id, type_id, type)
            )     