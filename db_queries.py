"""Импортируем необходимые библиотеки для взаимодействия с БД"""
import os
import psycopg
from psycopg.rows import dict_row # Возможность преображения результатов SQL-запросов из кортежей в словари



def get_db_url():
    """Путь - обращение - к облачной БД"""
    return os.environ.get(
        "DATABASE_URL"
    )

def create_data():
    """Создание структурированной БД"""
    with psycopg.connect(get_db_url(), row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute("...")
        conn.commit()

def fetch_all_data():
    """Все исходные таблицы БД"""
    with psycopg.connect(get_db_url(), row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            # SELECT...

            # 1.Группы учащихся
            cur.execute("...")
            groups = cur.fetchall()

            # 2.Предметы
            cur.execute("...")
            subjects = cur.fetchall()

            # 3.Преподаватели (рассматривать с точки зрения их возможности, то есть с условием is_activebegint)
            cur.execute("...")
            teachers = cur.fetchall()

            # 4.Аудитории
            cur.execute("...")
            rooms = cur.fetchall()

            # 5.Расписание звонков
            cur.execute("...")
            time_slots = cur.fetchall()

            # 6.Учебный план (CURRICULUM)
            cur.execute("...")
            curriculum = cur.fetchall()

            # 7.Доступность преподавателей (отбирай только доступные)
            cur.execute("...")
            teacher_avail = cur.fetchall()

            # 8.Доступность аудиторий (отбирай только доступные)
            cur.execute("...")
            room_avail = cur.fetchall()

    return {
        "groups": groups,
        "subjects": subjects,
        "teachers": teachers,
        "rooms": rooms,
        "time_slots": time_slots,
        "curriculum": curriculum,
        "teacher_avail": teacher_avail,
        "room_avail": room_avail
    }


def save_schedule(rows): # в аргументах по предварительному пониманию будет дан список словарей сгенерированного расписания...
    """Сохранение созданного учебного расписания"""
    with psycopg.connect(get_db_url()) as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE schedule RESTART IDENTITY") # Мгновенная очистка БД без нагрузки

            if rows:
                # Запрос для массовой вставки сгенерированного расписания
                cur.execute(
                    "...",
                    rows,
                )

        conn.commit()


def get_schedule_week(num_w):
    with psycopg.connect(get_db_url(), row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            # Запрос на получение последнего сгенерированного расписания на определенную неделю
            # Факторы отбора данных зависят от их видового представления
            cur.execute(
                "...",
                (num_w,),
            )

            return cur.fetchall()
