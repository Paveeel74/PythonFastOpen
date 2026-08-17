import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))



from apps.add_apps import add_app
from apps.run_apps import run_app
from clear_console import clear_cmd
from apps.get_app_names import show_apps
from apps.delete_apps import delete_app
from combinations.create_combinations import create_combination
from combinations.run_apps_from_combination import run_app_from_combination
from combinations.get_all_combinations import show_all_names_from_combination
from combinations.delete_combinations import delete_combination

menu = """
========================================================
                    PYTHON FAST OPEN         
========================================================

[M] Menu:

    [1] Добавить быстрое открытие файла
    [2] Быстро открыть файл
    [3] Просмотр сохранённых приложений
    [4] Удалить сохранённое приложение

    [5] Создать комбинацию
    [6] Запустить комбинацию
    [7] Посмотреть созданные комбинации
    [8] Удалить комбинацию 

    [9] Очистить консоль
    [0] Выйти

========================================================
"""

print(menu)

while True:
    user_input = input("[T] Введите действие: \n[>] ")

    if user_input == "1":
        add_app()

    elif user_input == "2":
        run_app()

    elif user_input == "3":
        show_apps()

    elif user_input == "4":
        delete_app()

    elif user_input == "5":
        create_combination()

    elif user_input == "6":
        run_app_from_combination()

    elif user_input == "7":
        show_all_names_from_combination()

    elif user_input == "8":
        delete_combination()

    elif user_input == "9":
        clear_cmd()
        print(menu)

    elif user_input == "0":
        break



    else:
        print("[!] Неизвестный символ!Повторите попытку.")
