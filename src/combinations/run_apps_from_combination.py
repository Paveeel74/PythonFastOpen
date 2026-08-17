from database.requests_db import get_combination_from_db
from database.requests_db import get_app_path
import subprocess
import os

def run_app_from_combination():
    try:
        get_name = input("[T] Введите название комбинации,которую вы хотите запустить:\n[>] ")

        run_apps = get_combination_from_db(get_name)

        if not run_apps:
            print("[!] Комбинация не найдена!")
            return

        run_apps = run_apps.split()

        for app in run_apps:
            path = get_app_path(app)

            if path is None:
                print(f"[!] Приложение {app} не найдено! ")
                continue

            if not os.path.exists(path):
                print(f"[!] Приложение {app} не найдено по указанному пути!")
                continue


            subprocess.Popen(path)
            print(f"[!] Успешно открыто {app}")

    except Exception as e:
        print(f"[!] Ошибка {e}.")            
        








